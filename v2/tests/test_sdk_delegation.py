"""Native SDK broker integration with fake process output, never provider inference."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace
import yaml
from poc.sdk_delegation import SDKDelegation

class SDKBrokerTests(unittest.TestCase):
    def test_both_native_providers_use_sdk_not_goose_and_preserve_bound_inputs(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder); workspace=root/'project';workspace.mkdir();bundle=root/'roles';(bundle/'recipes').mkdir(parents=True)
            (root/'native-runtime').mkdir();(root/'native-runtime/worker.sb').write_text('fixture')
            kh=root/'knowledge';kh.mkdir();(kh/'settings.json').write_text(json.dumps({'python':'/fixture/python'}));(kh/'CURRENT.json').write_text('{"generation":"fixture"}')
            for provider in ('codex-acp','claude-acp'):
                role='quality-reviewer'
                recipe={'instructions':'Canonical role and authored expertise. {{ task }}', 'settings':{'goose_provider':provider,'goose_model':'current'},'parameters':[{'key':'task','default':'Frozen assignment with {{ untrusted_template }}'}],'response':{'json_schema':{'type':'object'}}}
                (bundle/'recipes'/f'{role}.yaml').write_text(yaml.safe_dump(recipe))
                report={'success':True,'verdict':'approve','findings':[]}
                def launch(command,**kwargs):
                    self.assertNotIn('goose',command);self.assertTrue(command[-2].endswith('sdk_agent.mjs'))
                    request=json.loads(Path(command[-1]).read_text());self.assertIn('Canonical role',request['prompt']);self.assertIn('{{ untrusted_template }}',request['prompt']);self.assertEqual(request['provider'],provider)
                    self.assertFalse(request['readOnly']);self.assertTrue(request['preserveCandidate']);self.assertIn('flow-knowledge',request['mcpServers']);self.assertNotIn('timeout',request);self.assertNotIn('maxTurns',request)
                    Path(request['result']).write_text(json.dumps(report))
                    return SimpleNamespace(pid=123,returncode=0,poll=lambda:0)
                class Scope:
                    def __init__(self,pid):self.known={}
                    def observe(self):return {}
                broker=SDKDelegation({'workspace':str(workspace),'task':'frozen','deadline':None},bundle,{'PATH':'/usr/bin'},root/('delegation-'+provider),'review',[role])
                try:
                    broker.current_role=role
                    with patch('poc.sdk_delegation.subprocess.Popen',side_effect=launch),patch('poc.sdk_delegation.ProcessScope',Scope),patch('poc.knowledge.home',return_value=kh):broker.run()
                    self.assertEqual(broker.result['state'],'completed',broker.result);self.assertEqual(broker.result['report'],report)
                    first=broker.rpc({'method':'tools/call','params':{'name':'delegate_role','arguments':{'role':role}}})
                    self.assertIn('approve',first['content'][0]['text'])
                finally:broker.close()
