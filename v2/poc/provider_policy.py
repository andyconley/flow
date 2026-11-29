"""Machine-owned provider policy; projects cannot enable local inference."""
from pathlib import Path
import tomllib

NATIVE = {'codex-acp', 'claude-acp', 'chatgpt_codex'}

def policy():
    path = Path.home()/'.flow/user/runtime.toml'
    return tomllib.loads(path.read_text()).get('execution_policy', {}) if path.is_file() else {}

def native_only():
    settings = policy()
    return settings.get('native_only') is True or settings.get('ollama_enabled', False) is not True

def require(provider):
    if provider in NATIVE:
        return
    if provider in {'ollama', 'local-codex'} and not native_only():
        return
    raise ValueError('Flow uses Codex or Claude; provider '+str(provider)+' is disabled. Ollama requires machine configuration execution_policy.native_only=false and ollama_enabled=true.')

def native_knowledge():
    return native_only()
