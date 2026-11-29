"""Explicit machine opt-in for retained local-path regression tests.

These fixtures exercise fake local providers, never production model inference.
The temporary HOME also carries the opt-in into disposable child processes.
"""
from pathlib import Path
import os
import tempfile
from unittest.mock import patch


def local_inference_fixture(cls):
    original = cls.setUp
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix='flow-local-policy-')
        self.addCleanup(folder.cleanup)
        home = Path(folder.name); config = home/'.flow/user/runtime.toml'
        config.parent.mkdir(parents=True)
        config.write_text('[execution_policy]\nollama_enabled = true\n')
        environment = patch.dict(os.environ, HOME=str(home))
        environment.start(); self.addCleanup(environment.stop)
        policy = patch('poc.provider_policy.policy', return_value={'ollama_enabled': True})
        policy.start(); self.addCleanup(policy.stop)
        original(self)
    cls.setUp = setUp
    return cls
