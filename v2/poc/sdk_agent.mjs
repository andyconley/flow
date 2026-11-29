/** Native specialist execution. No Goose loop, turn cap, or wall-clock timer. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export function codexOptions(request) {
  const config = {mcp_servers: request.mcpServers ?? {}};
  if (request.toolFree) Object.assign(config, {features: {shell_tool:false, unified_exec:false, apps:false, browser_use:false, sleep_tool:false, tool_suggest:false}, project_doc_max_bytes:0});
  return {
    client: {codexPathOverride: process.env.CODEX_PATH, env: {...process.env}, config},
    thread: {workingDirectory: request.workspace, skipGitRepoCheck: true,
      sandboxMode: request.readOnly ? 'read-only' : 'workspace-write', approvalPolicy: 'never',
      ...(request.toolFree ? {webSearchMode:'disabled'} : {}),
      ...(request.model && !['current', 'default', 'inherit'].includes(request.model) ? {model: request.model} : {})},
  };
}

export async function execute(request, {codexModule, claudeModule, signal, emit = () => {}}) {
  if (!['codex-acp', 'claude-acp'].includes(request.provider)) throw new Error('SDK workers require Codex or Claude');
  const prompt = request.prompt+'\nReturn exactly one JSON object matching this schema, without Markdown fences: '+JSON.stringify(request.schema);
  if (request.provider === 'codex-acp') {
    const {client, thread} = codexOptions(request);
    const agent = new codexModule.Codex(client).startThread(thread);
    const {events} = await agent.runStreamed(prompt, {signal});
    let final = '';
    for await (const event of events) {
      emit(event);
      if (event.type === 'item.completed' && event.item?.type === 'agent_message') final = event.item.text;
      if (event.type === 'turn.failed' || event.type === 'error') throw new Error(JSON.stringify(event.error ?? event.message));
    }
    return JSON.parse(final);
  }
  let report;
  let permission;
  const controller = new AbortController();
  const cancel = () => controller.abort();
  if (signal?.aborted) cancel();
  signal?.addEventListener('abort', cancel, {once: true});
  try {
    const options = {cwd: request.workspace, abortController: controller,
      env: {...process.env, HOME: process.env.FLOW_V2_CLAUDE_USER_HOME ?? process.env.HOME},
      pathToClaudeCodeExecutable: process.env.FLOW_V2_CLAUDE_BINARY,
      settingSources: [], permissionMode: 'default', persistSession: false,
      mcpServers: request.mcpServers ?? {},
      canUseTool: async (tool, input) => {
        permission = {tool, input};
        return {behavior: 'deny', message: 'Native permission required; ask the operator to authorize this action.'};
      },
      ...(request.model && !['current', 'default', 'inherit'].includes(request.model) ? {model: request.model} : {}),
    };
    for await (const event of claudeModule.query({prompt, options})) {
      emit(event);
      if (event.type === 'result') {
        if (event.is_error || event.subtype !== 'success') throw new Error(JSON.stringify(event.errors ?? event.subtype));
        report = event.structured_output ?? JSON.parse(event.result);
      }
    }
    if (permission) return {success: false, verdict: 'blocked', summary: 'Native permission required', findings: [], verification: [], limitations: ['Permission required for '+permission.tool], permission_required: permission};
    if (!report) throw new Error('Claude SDK returned no structured result');
    return report;
  } finally { signal?.removeEventListener('abort', cancel); }
}

async function main() {
  const request = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const controller = new AbortController();
  process.on('SIGINT', () => controller.abort());
  process.on('SIGTERM', () => controller.abort());
  const base = new URL('../runtime/adapters/node_modules/', import.meta.url);
  // Resolve from the managed release, never a project-controlled node_modules.
  const load = async (name, file) => import(new URL(name+'/'+file, base));
  const dependencies = request.provider === 'codex-acp'
    ? {codexModule: await load('@openai/codex-sdk', 'dist/index.js')}
    : {claudeModule: await load('@anthropic-ai/claude-agent-sdk', 'sdk.mjs')};
  const report = await execute(request, {...dependencies, signal: controller.signal,
    emit: event => process.stdout.write(JSON.stringify(event)+'\n')});
  fs.writeFileSync(request.result, JSON.stringify(report, null, 2)+'\n');
}
if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main().catch(error => { console.error(error.message); process.exitCode = 1; });
}
