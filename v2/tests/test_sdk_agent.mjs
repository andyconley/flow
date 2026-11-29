import test from 'node:test';
import assert from 'node:assert/strict';
import {execute, codexOptions} from '../poc/sdk_agent.mjs';

const request = {provider: 'codex-acp', workspace: '/tmp/project', prompt: 'Review', model: 'current', schema: {type: 'object'}};
test('Codex uses SDK with cancellation, native permissions and no Flow timer/turn cap', async () => {
  const controller = new AbortController(); let captured;
  const module = {Codex: class { constructor(options) { captured = {client: options}; } startThread(options) { captured.thread = options; return {runStreamed: async (prompt, options) => {captured.turn = options; return {events: (async function* () {yield {type: 'item.completed', item: {type: 'agent_message', text: '{"verdict":"approve"}'}};})()};}};}}};
  assert.deepEqual(await execute(request, {codexModule: module, signal: controller.signal}), {verdict: 'approve'});
  assert.equal(captured.turn.signal, controller.signal);
  assert.equal(captured.thread.approvalPolicy, 'never');
  assert.equal(captured.thread.model, undefined);
  assert.equal(captured.turn.maxTurns, undefined);
  assert.equal(captured.turn.timeout, undefined);
});
test('Claude uses SDK with cancellation and permission denial surfaced as operator action', async () => {
  let options;
  const module = {query: ({options: value}) => { options = value; return (async function* () { await options.canUseTool('Bash', {command: 'publish'}); yield {type: 'result', subtype: 'success', structured_output: {verdict: 'approve'}}; })(); }};
  const report = await execute({...request, provider: 'claude-acp'}, {claudeModule: module});
  assert.equal(report.verdict, 'blocked'); assert.equal(report.permission_required.tool, 'Bash');
  assert.equal(options.permissionMode, 'default'); assert.equal(options.maxTurns, undefined); assert.equal(options.maxBudgetUsd, undefined);
});
test('provider failure and invalid JSON cannot become successful reports', async () => {
  const module = {Codex: class {startThread() {return {runStreamed: async () => ({events: (async function* () {yield {type: 'turn.failed', error: {message: 'account unavailable'}};})()})};}}};
  await assert.rejects(execute(request, {codexModule: module}), /account unavailable/);
  await assert.rejects(execute({...request, provider: 'ollama'}, {}), /require Codex or Claude/);
});
test('read-only native sandbox and maintained knowledge are supplied to Codex', () => {
  const options = codexOptions({...request, readOnly: true, mcpServers: {knowledge: {command: 'python', args: ['stdio.py']}}});
  assert.equal(options.thread.sandboxMode, 'read-only'); assert.ok(options.client.config.mcp_servers.knowledge);
});

test('installed Codex SDK aborts its actual child process without a model call', {skip: !process.env.FLOW_TEST_CODEX_SDK}, async () => {
  const fs = await import('node:fs/promises'); const os = await import('node:os'); const path = await import('node:path');
  const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'flow-sdk-cancel-'));
  const fake = path.join(directory, 'codex'); const pidFile = path.join(directory, 'pid');
  await fs.writeFile(fake, '#!'+process.execPath+'\nrequire("fs").writeFileSync('+JSON.stringify(pidFile)+',String(process.pid)); console.log(JSON.stringify({type:"thread.started",thread_id:"fixture"})); setInterval(()=>{},1000);\n', {mode:0o755});
  const old = process.env.CODEX_PATH; process.env.CODEX_PATH = fake;
  const controller = new AbortController(); let observed = false;
  try {
    const module = await import(process.env.FLOW_TEST_CODEX_SDK);
    await assert.rejects(execute(request, {codexModule: module, signal: controller.signal, emit: event => {
      if (event.type === 'thread.started') { observed = true; controller.abort(); }
    }}), /abort/i);
    assert.equal(observed, true);
    const pid = Number(await fs.readFile(pidFile, 'utf8'));
    // SDK teardown can finish just after its abort rejection.
    let alive = true;
    for (let attempt=0; attempt<20 && alive; attempt++) {
      try { process.kill(pid, 0); await new Promise(resolve=>setTimeout(resolve,25)); } catch { alive = false; }
    }
    assert.equal(alive, false, 'SDK child survived cancellation');
  } finally { if (old === undefined) delete process.env.CODEX_PATH; else process.env.CODEX_PATH = old; await fs.rm(directory,{recursive:true,force:true}); }
});
