"""Goose coordinates; frozen Flow roles execute through the native agent SDKs."""
import json
import os
from pathlib import Path
import subprocess
import threading
import time
import yaml
from .native_delegation import Delegation
from .lifecycle import ProcessScope
from .contracts import digest_tree
from .runtime_env import node_binary
from .provider_policy import require


class SDKDelegation(Delegation):
    """Reuse the operator-owned socket, cancellation and atomic evidence writer."""
    def __init__(self, state, bundle, env, evidence, operation, sources):
        self.sources = set(sources)
        self.results = {}
        self.current_role = None
        # The base constructor owns the transport; its old provider-specific
        # worker is overridden below and is never invoked.
        profile = {'provider': 'claude-acp', 'model': 'default', 'name': 'sdk-dispatch'}
        from .implementation_profiles import fingerprint
        profile['sha256'] = fingerprint(profile)
        super().__init__(state, profile, bundle, env, '', evidence, operation='review')
        self.evidence.chmod(0o700)
        self.operation = operation
        self.tool = 'delegate_role'
        self.result.update(operation=operation, transport='native-sdk', roles=sorted(self.sources))
        self.result.pop('model', None); self.result.pop('model_digest', None)
        self.save()

    def rpc(self, request):
        if request.get('method') == 'tools/list':
            return {'tools': [
                {'name': 'delegate_role', 'description': 'Execute a frozen Flow specialist through its native SDK. Poll delegation_status until terminal before another dispatch.',
                 'inputSchema': {'type': 'object', 'properties': {'role': {'type': 'string', 'enum': sorted(self.sources)}}, 'required': ['role'], 'additionalProperties': False}},
                {'name': 'delegation_status', 'description': 'Wait for the current specialist and return its report.', 'inputSchema': {'type': 'object', 'properties': {}, 'additionalProperties': False}}]}
        if request.get('method') != 'tools/call':
            return super().rpc(request)
        params = request.get('params', {}); name = params.get('name'); args = params.get('arguments', {})
        if name == 'delegate_role':
            if set(args) != {'role'} or args['role'] not in self.sources:
                raise ValueError('Select an available frozen role; no provider or scope overrides')
            with self.lock:
                if self.result['state'] == 'running':
                    raise ValueError('Wait for the current role before another dispatch')
                if args['role'] in self.results:
                    return self.reply(self.results[args['role']])
                if self.stop_requested.is_set():
                    raise ValueError('Operator stopped this dispatch')
                self.current_role = args['role']; self.done.clear()
                self.result = {'state': 'running', 'role': self.current_role, 'operation': self.operation, 'started': time.time()}
                self.save()
                self.worker = threading.Thread(target=self.run, daemon=True); self.worker.start()
        elif name == 'delegation_status':
            if args: raise ValueError('Status accepts no arguments')
            if self.result['state'] == 'running': self.done.wait(15)
        else: raise ValueError('Unknown SDK delegation tool')
        with self.lock: return self.reply(self.result)

    def reply(self, result):
        return {'content': [{'type': 'text', 'text': json.dumps(result)}], 'isError': result['state'] == 'failed'}

    def run(self):
        role = self.current_role
        directory = self.evidence/role
        try:
            directory.mkdir(mode=0o700)
            recipe = yaml.safe_load((self.bundle/'recipes'/(role+'.yaml')).read_text())
            settings = recipe['settings']; provider = settings['goose_provider']; require(provider)
            if provider not in {'codex-acp', 'claude-acp'}: raise ValueError('SDK specialists require Codex or Claude; local recipes must be explicitly reconfigured')
            prompt = recipe['instructions']
            # Bound parameter defaults are data, never rendered as a template.
            for parameter in recipe.get('parameters', []):
                if 'default' in parameter: prompt += '\n'+parameter['key']+':\n'+str(parameter['default'])
            prompt += '\nYou are the delegated '+role+'. Perform the assigned role directly. Existing native permissions and external-action approvals apply. Report actual verification and limitations.'
            if self.operation.startswith('shape-'):
                prompt += '\nOperation authority: research and planning only for '+self.operation+'. Do not implement, edit the project, install, deploy or grant approval. This assignment takes precedence over generic implementation responsibility text in the role recipe. Return substantive research and recommendations in your report.'
            elif self.operation == 'review':
                prompt += '\nOperation authority: independent review only. Inspect the actual candidate; do not silently fix it or implement changes.'
            prompt += '\nCandidate revision: '+str(self.state.get('candidate'))
            request = {'provider': provider, 'model': settings['goose_model'], 'workspace': self.state['workspace'], 'prompt': prompt,
                       'readOnly': False, 'preserveCandidate': self.operation != 'implement' or role in {'quality-reviewer','security-reviewer'}, 'schema': recipe.get('response', {}).get('json_schema', {'type': 'object'}), 'result': str(directory/'result.json')}
            from .knowledge import home, read
            kh = home(); config = read(kh/'settings.json', {})
            if config.get('python') and read(kh/'CURRENT.json'):
                request['mcpServers'] = {'flow-knowledge': {'command': config['python'], 'args': [str(Path(__file__).with_name('knowledge_runtime')/'stdio.py'), str(kh)]}}
            (directory/'request.json').write_text(json.dumps(request))
            before = digest_tree(self.state['workspace'])
            command = ['/usr/bin/sandbox-exec', '-f', self.env.get('FLOW_V2_SDK_SCOPE',str(self.evidence.parent/'native-runtime/worker.sb')), node_binary(), str(Path(__file__).with_name('sdk_agent.mjs')), str(directory/'request.json')]
            with (directory/'events.jsonl').open('w') as out, (directory/'stderr.log').open('w') as err:
                if self.stop_requested.is_set(): raise RuntimeError('Operator stopped before specialist start')
                child = subprocess.Popen(command, cwd=self.state['workspace'], env=self.env, stdout=out, stderr=err, start_new_session=True)
                try:self.scope = ProcessScope(child.pid)
                except Exception:
                    import signal
                    os.killpg(child.pid, signal.SIGTERM)
                    try:child.wait(timeout=5)
                    except subprocess.TimeoutExpired:os.killpg(child.pid, signal.SIGKILL);child.wait(timeout=5)
                    raise
                try:
                    while child.poll() is None:
                        self.scope.observe()
                        with self.lock:
                            self.result.update(pid=child.pid, processes=self.scope.known); self.save()
                        if self.stop_requested.is_set():
                            self.scope.stop(); child.wait(); raise RuntimeError('Operator stopped specialist')
                        time.sleep(.25)
                finally:
                    if self.scope.observe(): self.scope.stop()
            if child.returncode: raise RuntimeError('Native SDK failed; inspect '+str(directory/'stderr.log'))
            report = json.loads((directory/'result.json').read_text())
            import jsonschema
            if not report.get('permission_required'): jsonschema.validate(report, request['schema'])
            candidate = digest_tree(self.state['workspace'])
            if request['preserveCandidate'] and before != candidate: raise RuntimeError('Research/reviewer changed candidate; inspect effects')
            result = {'state': 'completed', 'role': role, 'provider': provider, 'model': settings['goose_model'], 'report': report, 'candidate': candidate, 'before': before, 'finished': time.time(), 'output': str(directory/'events.jsonl')}
        except Exception as error:
            result = {'state': 'failed', 'role': role, 'reason': str(error), 'finished': time.time()}
        with self.lock:
            self.result.update(result); self.results[role] = dict(self.result); self.save()
        self.done.set()

    def close(self):
        super().close()
        alive = self.scope.observe() if self.scope else {}
        with self.lock:
            self.result.update(quiescent=not alive, alive=list(alive))
            if alive:self.result.update(state='uncertain', reason='Native specialist processes remain; reconcile before another dispatch')
            self.save()
