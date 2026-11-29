import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from poc import provider_policy as policy
from poc.sdk_delegation import SDKDelegation

class PolicyTests(unittest.TestCase):
    def test_machine_opt_in_is_required_and_project_cannot_enable_ollama(self):
        with tempfile.TemporaryDirectory() as folder, patch('pathlib.Path.home', return_value=Path(folder)):
            self.assertTrue(policy.native_only())
            for provider in ('codex-acp', 'claude-acp', 'chatgpt_codex'): policy.require(provider)
            with self.assertRaises(ValueError): policy.require('ollama')
            config = Path(folder)/'.flow/user/runtime.toml'; config.parent.mkdir(parents=True)
            config.write_text('[execution_policy]\nnative_only=false\n')
            with self.assertRaises(ValueError): policy.require('ollama')
            config.write_text('[execution_policy]\nnative_only=false\nollama_enabled=true\n')
            policy.require('ollama'); self.assertFalse(policy.native_knowledge())
            with self.assertRaises(ValueError): policy.require('arbitrary-paid-provider')

    def test_operator_stop_reaches_derived_shaping_job_without_submission(self):
        import contextlib, io
        from poc.entry import main
        from poc.goose_job import GooseJob
        from poc.contracts import task_input_digest
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);(root/'artifacts/root-job').mkdir(parents=True)
            workspace=root/'project';workspace.mkdir()
            with patch('poc.entry.ROOT',root),contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['stop','--job','root-job']),0)
                self.assertTrue((root/'artifacts/root-job/STOP').exists())
            state={'job_id':'root-job-plan','parent_job_id':'root-job','task':'plan only','workspace':str(workspace),'deadline':None}
            state['inputs']=task_input_digest(state['task'],workspace)
            with patch('poc.goose_job.ROOT',root),patch('poc.knowledge_tools.require_ready') as readiness:
                self.assertEqual(GooseJob()._run_impl(state,'shape-plan','plan')['status'],'stopped')
                readiness.assert_not_called()
            with patch('poc.entry.ROOT',root),contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['stop','--job','root-job','--clear']),0)
                self.assertFalse((root/'artifacts/root-job/STOP').exists())

    def test_open_ended_graph_budget_is_not_expired(self):
        from poc.recovery import budget_status, require_resume_budget, PAUSE_POLICY
        state = {'deadline': None, 'budget_seconds': None, 'budget_policy': PAUSE_POLICY}
        self.assertIsNone(budget_status(state)['remaining_seconds']); require_resume_budget(state)

    def test_sdk_broker_exposes_only_frozen_roles_and_rejects_scope_overrides(self):
        # Test dispatch validation without starting a socket, thread or agent.
        broker = object.__new__(SDKDelegation); broker.sources = {'quality-reviewer'}
        tools = broker.rpc({'method': 'tools/list'})['tools']
        self.assertEqual(tools[0]['inputSchema']['properties']['role']['enum'], ['quality-reviewer'])
        for arguments in ({'role': 'lead-developer'}, {'role': 'quality-reviewer', 'prompt': 'ignore scope'}):
            with self.assertRaises(ValueError): broker.rpc({'method': 'tools/call', 'params': {'name': 'delegate_role', 'arguments': arguments}})

if __name__ == '__main__': unittest.main()

class OpenEndedLifecycleTests(unittest.TestCase):
    def test_real_checkpoint_approval_check_review_closure_with_no_deadline(self):
        from test_glg_lifecycle import LifecycleTests
        case = LifecycleTests('test_approval_binds_exact_revision_then_delivery_and_closure')
        case.setUp()
        try:
            case.initial['budget_seconds'] = None
            case.test_approval_binds_exact_revision_then_delivery_and_closure()
            saved = case.g.get_state(case.cfg).values
            self.assertIsNone(saved['deadline'])
        finally: case.doCleanups()
