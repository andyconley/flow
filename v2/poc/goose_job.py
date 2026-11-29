"""One operator boundary with frozen native role capabilities; reconcile intents first."""
import json,os,signal,subprocess,time,hashlib,sys
from pathlib import Path
from .runtime_env import ROOT,environment,scoped,goose_binary,WORKER_MAX_TURNS
from .evidence import final_object,delegations,native_sessions
from .contracts import task_input_digest
from .lifecycle import ProcessScope
from .native_errors import boundary_error

def store(path,data):
 # Raw UTF-8, never ASCII escapes: json.dumps writes U+1F7E2 as the surrogate
 # pair 🟢, which Goose's recipe parser rejects as an invalid escape.
 tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf-8');tmp.replace(path)

def finding_text(findings,limit=2000):
 """Legacy-string form of reported findings, for results that failed structure checks."""
 rows=[]
 for item in findings if isinstance(findings,list) else []:
  if isinstance(item,str):text=item
  elif isinstance(item,dict):
   text=': '.join(str(item[k]) for k in ('id','message') if item.get(k)) or json.dumps(item,ensure_ascii=False,sort_keys=True)
   if item.get('evidence'):text+=' (evidence: '+str(item['evidence'])+')'
  else:text=json.dumps(item,ensure_ascii=False)
  rows.append(text[:limit])
 return rows

class GooseJob:
 def __init__(self,model='current',timeout=None,provider='codex-acp',native_boundary=False,role_bundle=None,namespace_compat=None,implementation_profile=None):self.implementation_profile=implementation_profile;self.role_bundle=Path(role_bundle).resolve() if role_bundle else ROOT/'role-bundle';self.model=model;self.timeout=timeout;self.provider=provider;self.native_boundary=native_boundary;self.namespace_compat=namespace_compat
 def _run(self,s,kind,prompt,provider_override=None):
  self._delegation=None
  result=None
  import threading
  previous_handler=None
  if threading.current_thread() is threading.main_thread():
   previous_handler=signal.getsignal(signal.SIGTERM)
   def interrupted(signum,frame):raise KeyboardInterrupt('Operator terminated Flow')
   signal.signal(signal.SIGTERM,interrupted)
  try:
   result=self._run_owned(s,kind,prompt,provider_override);return result
  finally:
   if previous_handler is not None:signal.signal(signal.SIGTERM,previous_handler)
   if self._delegation:
    self._delegation.close()
    if result is not None:
     result['specialist_cleanup']={'quiescent':self._delegation.result.get('quiescent'),'alive':self._delegation.result.get('alive',[])}
     if self._delegation.result.get('alive'):result.update(status='uncertain',quiescent=False)
     if result.get('output'):store(Path(result['output']).with_suffix('.json'),result)
 def _run_owned(self,s,kind,prompt,provider_override=None):
  from .knowledge import home as knowledge_home,read
  enabled=self.namespace_compat if self.namespace_compat is not None else read(knowledge_home()/'native-transport.json',{}).get('namespace_compat',False)
  if not enabled or (provider_override or self.provider)!='codex-acp':return self._run_impl(s,kind,prompt,provider_override)
  from .native_runtime import local_codex_provider
  from .local_responses import LocalResponsesBridge
  info=local_codex_provider()
  if not info:return {'status':'blocked','submitted':False,'source':'namespace_compat','reason':'Explicit namespace adapter requires a credential-free loopback Codex provider'}
  folder=ROOT/'artifacts'/s['job_id'];folder.mkdir(parents=True,exist_ok=True)
  index=f"{s.get('corrections',0)+1}-{s.get('resume_epoch',0)}" if self.role_bundle else s.get('attempt',0)+1
  if (folder/f'{kind}-{index}.json').exists():return self._run_impl(s,kind,prompt,provider_override)
  audit=folder/'wire'/(kind+'-'+str(index)+'-'+str(time.time_ns())+'.json');audit.parent.mkdir(exist_ok=True)
  with LocalResponsesBridge(info[1],audit) as bridge:
   return self._run_impl(s,kind,prompt,provider_override,namespace_endpoint=bridge.endpoint,namespace_audit=str(audit))
 def _run_impl(self,s,kind,prompt,provider_override=None,namespace_endpoint=None,namespace_audit=None):
  provider=provider_override or self.provider
  from .implementation_profiles import validate as validate_profile
  try:validate_profile(self.implementation_profile)
  except ValueError as error:return {'status':'scope_required','submitted':False,'reason':str(error)}
  if kind in {'implement','review'} and self.implementation_profile and s.get('implementation_profile_digest')!=self.implementation_profile['sha256']:
   return {'status':'scope_required','submitted':False,'reason':'Implementation profile differs from approved work configuration'}
  if s['inputs']!=task_input_digest(s['task'],s['workspace'],s.get('project_context','')):return {'status':'scope_required' if self.role_bundle else 'blocked','reason':'approved task/check inputs changed'}
  budget=self.timeout
  if s.get('deadline') is not None:budget=min(budget,s['deadline']-time.time()) if budget is not None else s['deadline']-time.time()
  if budget is not None and budget<=0:return {'status':'timeout','reason':'Approved workflow time budget exhausted; no execution submitted'}
  stop_directory=ROOT/'artifacts'/s.get('parent_job_id',s['job_id']);stop_directory.mkdir(parents=True,exist_ok=True)
  stop_file=stop_directory/'STOP'
  if stop_file.exists():return {'status':'stopped','reason':'Operator stop is recorded; inspect partial effects before explicitly clearing the stop'}
  index=f"{s.get('corrections',0)+1}-{s.get('resume_epoch',0)}" if self.role_bundle else s.get('attempt',0)+1; p=ROOT/'artifacts'/s['job_id']/f'{kind}-{index}.json';p.parent.mkdir(parents=True,exist_ok=True)
  if p.exists():
   prior=json.loads(p.read_text())
   if prior['inputs']!=s['inputs']:return {'status':'blocked','reason':'input identity changed'}
   if prior['status'] in {'completed','permission_required','scope_required'}:return prior
   return self.reconcile_record(p)
  from .knowledge_tools import require_ready,KnowledgeUnavailable
  try:require_ready()
  except KnowledgeUnavailable as error:return {'status':'blocked','reason':str(error),'source':'knowledge_preflight','submitted':False}
  from .project_python import select
  try:python = select(s['workspace'], s.get('check_command'))
  except ValueError as error:return {'status':'scope_required','reason':str(error)}
  bound_task=s['task']+'\nOperation: '+kind+'\nCandidate revision: '+str(s.get('candidate','not yet checked'))
  if self.role_bundle:
   # Goose validates delegated role recipes only when the coordinator calls
   # delegate; refuse before launch instead of failing mid-session.
   from .project_context import delegate_parameter_error
   oversized=delegate_parameter_error(bound_task,s.get('project_context',''))
   if oversized:return {'status':'blocked','reason':oversized,'source':'delegate_preflight','submitted':False}
  record={'output':str(p.with_suffix('.jsonl')),'stderr':str(p.with_suffix('.stderr')),'status':'uncertain','inputs':s['inputs'],'workspace':s['workspace'],'started':time.time(),'kind':kind}
  if kind=='implement' and self.implementation_profile:record['implementation_profile']=self.implementation_profile
  if namespace_audit:record['namespace_wire_audit']=namespace_audit
  # Publish the uncertain native intent only after readiness checks succeed.
  instructions=ROOT/'runtime'/f'{s["job_id"]}-{kind}-{index}.md';instructions.write_text(prompt)
  output=p.with_suffix('.jsonl');err=p.with_suffix('.stderr')
  cmd=scoped([str(goose_binary()),'run','--no-profile','--with-builtin','developer','--with-builtin','summon','--provider',provider,'--model',self.model,'--max-turns','25','--max-tool-repetitions','3','--output-format','stream-json','--name',f'{s["job_id"]}-{kind}-{index}','--instructions',str(instructions)])
  env=environment(project=s['workspace'],provider=provider,model=self.model);env['GOOSE_PROVIDER']=provider;env['GOOSE_MODEL']=self.model
  if self.role_bundle:
   from .native_runtime import prepare
   from .role_renderer import bind_bundle
   selected=self.implementation_profile if kind=='implement' else None
   role_bundle = bind_bundle(self.role_bundle, p.parent/f'{kind}-{index}-roles-{time.time_ns()}',
                             bound_task,s.get('project_context',''),implementation_profile=selected)
   operation_sources=sorted(path.stem for path in (role_bundle/'recipes').glob('*.yaml'))
   from .provider_policy import native_only
   if native_only() and kind=='review':operation_sources=['quality-reviewer']
   pool=bool(self.implementation_profile and self.implementation_profile['provider']=='pool')
   if pool and kind in {'implement','review'}:
    from .implementation_profiles import allowed_sources
    operation_sources=allowed_sources(self.implementation_profile,kind)
   bound_bindings=None
   if pool:
    from .implementation_profiles import recipe_bindings
    bound_bindings=recipe_bindings(role_bundle,operation_sources)
   options={'provider':provider,'model':self.model,'check_command':s.get('check_command')}
   if selected:options['implementation_profile']=selected
   if namespace_endpoint:options['namespace_endpoint']=namespace_endpoint
   from .provider_preflight import check as provider_check,PreflightError
   try:
    profile, native_env = prepare(Path(s['workspace']), p.parent, role_bundle,**options)
    record['provider_preflight']=provider_check(role_bundle,provider,self.model,profile,native_env,s.get('deadline'),workspace=s['workspace'],sources=operation_sources)
   except PreflightError as error:
    return {'status':error.status,'reason':str(error),'source':'provider_preflight','submitted':False}
   except (OSError,ValueError,KeyError) as error:
    return {'status':'scope_required','reason':'Provider readiness configuration needs attention: '+str(error),'source':'provider_preflight','submitted':False}
   record['native_evidence_directory'] = native_env.get('FLOW_V2_ACP_EVIDENCE_DIR')
   record['native_client_error_file'] = native_env.get('FLOW_V2_CLIENT_ERROR_FILE')
   record['project_python'] = str(python) if python else None
   cmd=cmd[3:];cmd[0]=str(goose_binary())
   # Summon inherits session extensions, not recipe.extensions. Local workers
   # need the developer extension retained on their parent session.
   if not selected or selected['provider'] not in {'ollama','pool'}:
    position=cmd.index('developer');del cmd[position-1:position+1]
   env=native_env;env['GOOSE_PROVIDER']=provider;env['GOOSE_MODEL']=self.model;env['GOOSE_RECIPE_PATH']=str(role_bundle/'recipes');env['GOOSE_NATIVE_ACP_COMPLETION']='true'
   env['FLOW_V2_ROLE_SOURCES']=json.dumps(operation_sources)
   record['allowed_sources']=operation_sources
   if pool:
    env['FLOW_V2_FROZEN_PROVIDER_POOL']='1'
    env['FLOW_V2_FROZEN_RECIPE_BINDINGS']=json.dumps(bound_bindings,sort_keys=True)
    record['frozen_recipe_bindings']=bound_bindings
   for flag in ('--max-turns','--max-tool-repetitions'):
    if flag in cmd:
     position=cmd.index(flag);del cmd[position:position+2]
  from .provider_policy import native_only
  if native_only():
   prompt+='\nSDK execution contract: Goose coordinates only. Use delegate_role with a configured role name, then poll delegation_status until terminal. Do not use summon, implement, research or review directly. Delegate the primary role for this operation and consume its report before producing your result. Use additional Flow roles when useful. Native workers have no Flow turn cap.\n'
   instructions.write_text(prompt)
  if s.get('response_schema'):
   native_contract='\n\nFINAL response: exactly one JSON document matching this schema; no prose, headings or Markdown fences. '+('Do not call final_output; it is not a native tool. ' if provider.endswith('-acp') else '')+'Schema: '+json.dumps(s['response_schema'],sort_keys=True)
   contract={'version':'1.0.0','title':'Flow '+kind+' contract','description':'Managed task output contract','instructions':prompt,'prompt':prompt+native_contract,'response':{'json_schema':s['response_schema']}}
   contract_path=p.parent/'contracts'/(kind+'-'+str(index)+'.json');contract_path.parent.mkdir(parents=True,exist_ok=True);store(contract_path,contract)
   if provider.endswith('-acp'):
    # Native ACP consumes the user prompt; Goose-only system/recipe context is insufficient.
    instructions.write_text(prompt+native_contract)
   else:
    at=cmd.index('--instructions');del cmd[at:at+2]
    cmd+=['--recipe',str(contract_path)]
  from .provider_policy import native_only
  sdk_mode=native_only()
  if sdk_mode:
   from .sdk_delegation import SDKDelegation
   import shlex
   broker=SDKDelegation(s,role_bundle,env,p.parent/('delegation-'+kind+'-'+str(index)),kind,operation_sources)
   self._delegation=broker
   proxy=p.parent/'native-runtime/bin/flow-delegation-mcp'
   proxy.parent.mkdir(parents=True,exist_ok=True)
   proxy.write_text('#!/bin/sh\nexec '+shlex.join([sys.executable,str(Path(__file__).with_name('delegation_stdio.py')),str(broker.socket)])+'\n');proxy.chmod(0o755)
   cmd+=['--with-extension',str(proxy)]
   # Goose has coordination tools only; all specialists go through the SDK broker.
   for builtin in ('summon','developer'):
    if builtin in cmd:
     position=cmd.index(builtin);del cmd[position-1:position+1]
   sandbox=Path(profile)
   env['FLOW_V2_SDK_SCOPE']=str(sandbox)
   with sandbox.open('a') as scope_file:
    scope_file.write('\n(allow file-read* (subpath '+json.dumps(str(Path(__file__).parent.resolve()))+') (subpath '+json.dumps(str(broker.evidence))+'))\n(allow file-write* (subpath '+json.dumps(str(broker.evidence))+'))\n')
   record['delegation_capability']={'transport':'native-sdk','evidence':str(broker.evidence),'roles':operation_sources}
  elif kind in {'implement','review'} and self.implementation_profile and provider.endswith('-acp'):
   from .native_delegation import Delegation
   import shlex
   selected_role=self.implementation_profile
   if kind=='review':
    import yaml
    from .implementation_profiles import fingerprint
    settings=yaml.safe_load((role_bundle/'recipes/quality-reviewer.yaml').read_text())['settings']
    selected_role={'name':'quality-reviewer','provider':settings['goose_provider'],'model':settings['goose_model']};selected_role['sha256']=fingerprint(selected_role)
   broker=Delegation(s,selected_role,role_bundle,env,goose_binary(),p.parent/('delegation-'+kind+'-'+str(index)),operation=kind)
   self._delegation=broker
   proxy=p.parent/'native-runtime/bin/flow-delegation-mcp'
   proxy.parent.mkdir(parents=True,exist_ok=True)
   proxy.write_text('#!/bin/sh\nexec '+shlex.join([sys.executable,str(Path(__file__).with_name('delegation_stdio.py')),str(broker.socket)])+'\n');proxy.chmod(0o755)
   cmd+=['--with-extension',str(proxy)]
   record['delegation_capability']={'transport':'stdio over existing Unix permission','bound_model':selected_role['model'],'evidence':str(broker.evidence),'caller_overrides':False}
  from .knowledge_tools import attach
  if self.role_bundle:cmd,env=attach(cmd,env)
  record['knowledge_attached']=env.get('FLOW_KNOWLEDGE_READONLY')=='1'
  record['skill_availability']='available' if self.role_bundle else 'unavailable'
  import hashlib
  record['supplied_context']={'prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest(),'state':'supplied','basis':'exact coordinator prompt; child retrieval and application require separate observations'}
  from .device_context import settings
  record['context_configuration']=settings(s['workspace'],self.model)
  record['context_configuration']['context_tokens']=int(env['GOOSE_INPUT_LIMIT']) if env.get('GOOSE_INPUT_LIMIT') else None
  record['context_configuration']['application_basis']='captured launch environment; Goose Ollama maps GOOSE_INPUT_LIMIT to num_ctx'
  if self.role_bundle and s.get('deadline') is not None:
   budget=min(budget,max(0,s['deadline']-time.time())) if budget is not None else max(0,s['deadline']-time.time())
   if budget<=0:return {'status':'timeout','reason':'Approved workflow time budget exhausted during preflight; no execution submitted','submitted':False}
  from .attempt_evidence import receipt
  record['evidence_receipt']=receipt(record,f'{s["job_id"]}/{kind}-{index}')
  store(p,record) # Native invocation intent; a crash now requires reconciliation.
  with output.open('w') as out,err.open('w') as errors:
   child=subprocess.Popen(cmd,cwd=s['workspace'],env=env,stdout=out,stderr=errors,start_new_session=True)
   record.update(pid=child.pid,execution_scope=child.pid,processes={},supervisor_pid=os.getpid());store(p,record)
   try:scope=ProcessScope(child.pid)
   except PermissionError as error:
    # Record identity before observation, and stop the owned initial process group.
    # Detached descendants remain uncertain without process visibility; never retry.
    try:os.killpg(child.pid,signal.SIGTERM)
    except ProcessLookupError:pass
    try:child.wait(timeout=5)
    except subprocess.TimeoutExpired:
     os.killpg(child.pid,signal.SIGKILL);child.wait(timeout=5)
    record.update(status='permission_required',reason=str(error),exit=child.returncode,scope_uncertain=True)
    store(p,record);return record
   record['processes']=scope.known;store(p,record)
   deadline=time.monotonic()+budget if budget is not None else None
   next_observation=time.monotonic()
   try:
    while child.poll() is None:
     scope.observe();record['processes']=scope.known;store(p,record)
     if stop_file.exists():
      stopped=scope.stop();child.wait(timeout=5)
      record.update(status='stopped' if not scope.observe() else 'uncertain',reason='Operator requested stop; inspect partial effects before resuming',stop=stopped,quiescent=not scope.observe(),finished=time.time());store(p,record);return record
     if record.get('native_client_error_file') and Path(record['native_client_error_file']).is_file():
      scope.stop();child.wait(timeout=5)
      break
     if deadline is not None and time.monotonic()>deadline:
      stopped=scope.stop();child.wait(timeout=5)
      record.update(status='timeout' if not scope.observe() else 'uncertain',reason='timeout; do not resubmit without reconciliation',stop=stopped);self._observe(record,s,kind,index);store(p,record);return record
     if time.monotonic()>=next_observation:
      from .knowledge import home as knowledge_home,trigger
      try:
       kh=knowledge_home()
       record['knowledge_status']=trigger(kh) if (kh/'settings.json').exists() else {'state':'unconfigured'}
      except Exception as error:record['knowledge_status']={'state':'pending','error':str(error)}
      self._observe(record,s,kind,index);store(p,record);next_observation=time.monotonic()+5
     time.sleep(.25)
   finally:
    if child.poll() is None:
     record["stop"]=scope.stop();child.wait(timeout=5)
     record.update(status="stopped" if not scope.observe() else "uncertain",quiescent=not scope.observe(),finished=time.time());store(p,record)
   code=child.returncode
  deadline=time.monotonic()+2
  while scope.observe() and time.monotonic()<deadline:time.sleep(.1)
  alive=scope.observe()
  if alive:
   record['cleanup_after_provider_exit']=scope.stop()
   record['outlived_provider_root']=list(alive)
  alive=scope.observe()
  boundary=boundary_error(output.read_text()+'\n'+err.read_text()) if self.role_bundle else None
  if record.get('native_client_error_file') and Path(record['native_client_error_file']).is_file():
   boundary=boundary_error('Error: GLG_NATIVE_BOUNDARY:'+Path(record['native_client_error_file']).read_text()) or boundary
  if boundary:
   stopped=scope.stop() if alive else None
   record.update(status=boundary['kind'],native_error=boundary,reason=boundary['error'].get('message','Explicit native permission/scope boundary'),exit=code,quiescent=not scope.observe(),stop=stopped,finished=time.time())
   self._observe(record,s,kind,index);store(p,record);return record
  if code and provider=='chatgpt_codex' and 'Unattended OAuth is disabled' in err.read_text():
   record.update(status='permission_required',source='goose_auth',submitted=True,reason='Goose chatgpt_codex authentication is unavailable. Complete interactive Goose configure with the same private GOOSE_PATH_ROOT, then explicitly resume. Unattended OAuth was disabled; inspect preserved effects before resuming.',exit=code,quiescent=not alive,finished=time.time())
   self._observe(record,s,kind,index);store(p,record);return record
  record.update(status='completed' if code==0 and not alive else 'blocked',exit=code,quiescent=not alive,processes=scope.known,alive=list(alive),output=str(output),stderr=str(err),finished=time.time())
  broker=getattr(self,'_delegation',None)
  if broker:
   record['bound_delegation']=dict(broker.result)
   if hasattr(broker,'results'):record['sdk_dispatches']=dict(broker.results)
   from .contracts import digest_tree
   primary='lead-developer' if kind=='implement' else 'quality-reviewer' if kind=='review' else {'shape-define':'business-analyst','shape-solution':'solution-architect','shape-plan':'lead-developer'}.get(kind)
   if hasattr(broker,'results') and kind=='implement' and pool:
    primary=next((name for name in broker.results if name.startswith('implement-')),primary)
   primary_result=broker.results.get(primary,{}) if hasattr(broker,'results') else broker.result
   if hasattr(broker,'results') and primary_result:record['bound_delegation']=dict(primary_result)
   if record['status']=='completed' and (primary_result.get('state')!='completed' or broker.result.get('candidate')!=digest_tree(s['workspace'])):
    record.update(status='blocked',reason='Required bound role incomplete or candidate changed outside the delegated role')
  if record['status']=='completed' and s.get('response_schema'):

   import jsonschema
   try:jsonschema.validate(final_object(output),s['response_schema']);record['response_contract']={'passed':True}
   except (jsonschema.ValidationError,jsonschema.SchemaError) as error:
    record.update(status='blocked',reason='Native/task final response violates its JSON contract: '+error.message,response_contract={'passed':False})
  self._observe(record,s,kind,index);store(p,record);return record
 def _observe(self,record,s,kind,index):
  from .attempt_evidence import receipt
  try:record['evidence_receipt']=receipt(record,f'{s["job_id"]}/{kind}-{index}')
  except (OSError,ValueError,TypeError,AttributeError) as error:record['evidence_receipt']={'attempt_id':f'{s["job_id"]}/{kind}-{index}','state':'unavailable','reason':str(error)}
  from .monitoring import attach,context_for_usage
  attach(record,s['workspace'],f'{s["job_id"]}-{kind}-{index}')
  try:
   context=context_for_usage(s['workspace'],record['usage'],self.model,record.get('context_configuration'));record['context_monitoring']=context
   warned=set(record.get('context_warning_sessions',[]))
   for observation in context['observations']:
    if observation['warning'] and observation['session_id'] not in warned:
     print(f"Flow context observation: {observation['session_id']} last reported request {observation['last_reported_request_percent']:.1f}% of configured local window. {observation['warning']}",file=sys.stderr)
     warned.add(observation['session_id'])
   record['context_warning_sessions']=sorted(warned)
  except Exception as error:
   record['context_monitoring']={'available':False,'reason':str(error),'informational_only':True}
 def reconcile_record(self,p):
  r=json.loads(p.read_text())
  if r.get('status')=='completed':return r
  if r.get('processes'):
   scope=ProcessScope.__new__(ProcessScope);scope.root=r['pid'];scope.known={int(k):v for k,v in r['processes'].items()}
   alive=scope.observe()
   if alive:return {**r,'status':'blocked','reason':'observed execution processes still live','alive':list(alive)}
   from .evidence import events
   stream=list(events(r['output'])) if Path(r.get('output','')).is_file() else []
   if any(e.get('type')=='complete' for e in stream) and not any(e.get('type')=='error' for e in stream):
    return {**r,'status':'completed','reconciled':True,'exit':None,'quiescent':True,'reason':'observed processes absent; complete stream recovered; graph must recheck candidate'}
   reason='observed scope absent; no complete outcome; effects need explicit snapshot reconciliation'
  elif r.get('execution_scope'):
   reason='legacy group-only record cannot establish descendant quiescence'
  else:reason='submission may or may not have happened; reconcile before new attempt'
  return {**r,'status':'blocked','reason':reason}
 def reconcile(self,s):
  paths=sorted((ROOT/'artifacts'/s['job_id']).glob(f"{s.get('pending_kind','implement')}-*.json"))
  return self.reconcile_record(paths[-1]) if paths else {'status':'blocked','reason':'missing attempt record'}
 def implement(self,s):return self._role_operation(s,'implement')
 def review(self,s):return self._role_operation(s,'review')

 def shape(self,s,stage,assignment):
  from .project_context import render, context_budget
  from .artifacts import Artifacts, brief_schema
  roles={'define':'business-analyst','solution':'solution-architect','plan':'lead-developer'}
  task=json.dumps({'stage':stage,'assignment':assignment,'approval':s['stage_authorization_ref']},sort_keys=True)
  context=render(Artifacts(s['workspace'],s['work_id']).read(s['context_ref'])['payload'],budget=context_budget(task))
  state={**s,'task':task,'project_context':context,'inputs':task_input_digest(task,s['workspace'],context),
         'parent_job_id':s['job_id'],'job_id':s['job_id']+'-'+stage+'-'+s['stage_authorization_ref']['revision'][:12],
         'deadline':time.time()+s['budget_seconds'] if s.get('budget_seconds') is not None else None,'corrections':0,'resume_epoch':0}
  prompt=f'''You are the Goose coordinator for Flow's {stage} stage. LangGraph owns dispatch and durable state; the native host is only the conversational interface and human approval surface.
Delegate through converted role source {roles[stage]} and other configured specialists as appropriate. You own research coordination, comparison, synthesis and the proposed stage result. Do not ask the host model to do research, delegate specialists or write the plan. Ask consequential questions in findings for the human.
Assignment: {task}
Project context: {context}
Research/planning authority only. No implementation, install, deployment, new login or automatic approval. Preserve existing scope and permission boundaries. Return only JSON with outcome completed|blocked|permission_required|scope_required, content containing substantive findings and limitations. Plan may additionally return brief matching the supplied schema, including executable check_command argv. Earlier stages may describe planned verification in content. Map every acceptance criterion using coverage (automated, manual or uncovered with evidence), declare check_scope smoke or acceptance and prerequisite executable names. Never claim a smoke command proves all requirements. Preserve research in content for targeted brief-only repair. Human approval remains mandatory; no stage result grants implementation authority.'''
  contract={'type':'object','properties':{'outcome':{'type':'string'},'content':{'type':'string'},'brief':brief_schema(executable=stage=='plan')},'required':['outcome','content'],'additionalProperties':False}
  result=self._run({**state,'response_schema':contract},'shape-'+stage,prompt)
  # Retain raw evidence in the project work item, independent of runtime cleanup.
  result=dict(result)
  for channel in ('output','stderr'):
   if result.get(channel):
    try:result[channel+'_content']=Path(result[channel]).read_text()
    except OSError as error:result[channel+'_retention_error']=str(error)
  if result.get('status')=='blocked' and result.get('exit')==0 and result.get('quiescent') is True and result.get('response_contract',{}).get('passed') is False:
   # A rejected brief must not discard otherwise valid completed research.
   # Never salvage provider failures, uncertain effects or malformed envelopes.
   import jsonschema
   report=final_object(result['output'])
   envelope={**contract,'properties':{**contract['properties'],'brief':{}}}
   try:jsonschema.validate(report,envelope)
   except (jsonschema.ValidationError,jsonschema.SchemaError):pass
   else:
    if 'brief' in report and report.get('outcome') in {'completed','blocked','permission_required','scope_required'} and isinstance(report.get('content'),str) and report['content'].strip():
     return {'status':report['outcome'],'content':report['content'],'brief':report['brief'],'runtime':result}
  if result['status']!='completed':return result
  report=final_object(result['output'])
  status=report.get('outcome')
  if status not in {'completed','blocked','permission_required','scope_required'} or not isinstance(report.get('content'),str) or not report['content'].strip():
   return {'status':'blocked','reason':'Stage coordinator did not return the required substantive result','runtime':result}
  return {'status':status,'content':report['content'],'runtime':result,**({'brief':report['brief']} if 'brief' in report else {})}

 def _role_operation(self,s,kind):
  roles=[p.stem for p in (self.role_bundle/'recipes').glob('*.yaml')]
  implementation_instruction='Delegate actual implementation, normally using lead-developer, and consume its result.'
  parameter_instruction='Use the delegate parameters object only when refining a role assignment; preserve the approved scope.'
  if self.implementation_profile:
   implementation_instruction=('Use the callable MCP delegate_implementation tool (flow-delegation-mcp) to start the bound lead-developer. Poll delegation_status while running, then consume its completed report. Do not search for a summon shell command or edit directly. ' if self.provider.endswith('-acp') else 'Delegate actual implementation to source lead-developer using its frozen implementation profile. ')+'Do not edit directly or override its provider/model. Consume the worker result.'
  if self.implementation_profile and self.implementation_profile['provider']=='pool':
   choices=self.implementation_profile['profiles']
   parameter_instruction='Task and project_context parameters are frozen defaults. Do not send parameters, provider, model, extensions, working_dir or temperature overrides. Use instructions only to clarify the approved assignment.'
   implementation_instruction='Choose the best suitable approved implementation source using Goose summon delegate; explain your selection, actually dispatch it, then consume its result. Do not implement yourself. Approved choices: '+json.dumps([{'source':'implement-'+r['name'],'provider':r['provider'],'model':r['model']} for r in choices])+'. Do not override recipe provider/model or task scope.'
   from .implementation_profiles import allowed_sources
   roles=allowed_sources(self.implementation_profile,kind)
  prompt=f"""You are Goose's implementation coordinator. Use the converted role recipes available through summon; select appropriate roles and configured providers yourself. Available roles: {', '.join(sorted(roles))}.
Approved task: {s['task']}
Workspace: {s['workspace']}
Project context: {s.get('project_context','')}
Operation: {kind}. {implementation_instruction if kind=='implement' else ('Use callable MCP delegate_review to start the fixed private quality-reviewer in a FRESH session. Poll delegation_status until terminal; consume its verdict. Do not perform review yourself.' if self.implementation_profile and self.provider.endswith('-acp') else 'Delegate quality-reviewer in a FRESH session to inspect the actual candidate and independently run tests. Do not silently fix the candidate.')}
Every delegate call must select a converted role with source; do not use role-less ad-hoc delegates, which have no development extensions. Recipes default to this approved task and project_context. {parameter_instruction} Both roles have normal broad development tools under the same workspace permissions. No role-specific tool restrictions. No nested coordinators or background work. Use existing signed-in providers; no new login, API billing fallback or global settings changes. Existing credential and external-action approvals apply. Stop and report actual scope/permission blockers immediately; do not reinterpret them as correction work.
Previous findings: {json.dumps(s.get('findings',[]))}
Previous test results: {json.dumps(s.get('test_results',{}))}
Candidate revision: {s.get('candidate','not yet checked')}
Return only JSON with outcome, findings (array) and test_results (object). Outcomes: completed or correction for implementation; approve or request_changes for review; permission_required, scope_required or blocked for either. For review include candidate_revision exactly as supplied. Preserve actual failures and limitations in findings. Findings may be legacy strings or objects with id, message, evidence, anchor and optional resolution (state open/resolved/dismissed with evidence). Artifact anchors: type artifact, reference with exact path/revision. Code anchors: type code, project-relative path and SHA256 file-content revision, optional line. Report any applied_guidance separately as agent-reported application; retrieval alone does not prove application. Final acceptance belongs to the task graph. No automatic time or turn cap; the operator may stop execution. No merge or deployment."""
  contract={'type':'object','properties':{'outcome':{'type':'string'},'findings':{'type':'array','items':{'anyOf':[{'type':'string'},{'type':'object'}]}},'applied_guidance':{'type':'array'},'test_results':{'type':'object'},'candidate_revision':{'type':'string'}},'required':['outcome','findings','test_results'],'additionalProperties':False}
  try:result=self._run({**s,'response_schema':contract},kind,prompt)
  except PermissionError as error:result={'status':'permission_required','reason':str(error)}
  if result['status']!='completed':
   return result if kind=='implement' else {'outcome':result['status'],'blocked':True,'passed':False,'candidate':s.get('candidate'),'runtime':result,'reason':result.get('reason','Native review did not complete')}
  value=final_object(result['output'])
  if self.implementation_profile and self.implementation_profile['provider']=='pool' and not result.get('sdk_dispatches'):
   observed=delegations(result['output'])
   allowed={('implement-'+r['name']):r for r in self.implementation_profile['profiles']} if kind=='implement' else {'quality-reviewer':{'provider':'claude-acp','model':'opus'}}
   calls=[row for row in observed if row.get('source') in allowed and row.get('response_observed')]
   result['approved_pool_dispatches']=[{**row,'frozen_selection':allowed[row['source']]} for row in calls]
   if not calls:
    return {'status':'blocked','outcome':'blocked','blocked':True,'passed':False,'reason':'Required Goose pool dispatch/result consumption was not observed','runtime':result}
  delegated=result.get('bound_delegation',{}).get('report',{})
  if delegated.get('permission_required'):
   return {'status':'permission_required','outcome':'permission_required','blocked':True,'passed':False,'candidate':s.get('candidate'),'reason':'Native specialist requires operator permission','runtime':result}
  if kind=='implement' and delegated and (delegated.get('verdict') not in {'completed','implemented'} or delegated.get('success') is not True) and value.get('outcome')=='completed':
   return {'status':'blocked','reason':'Coordinator completion contradicts specialist result','runtime':result}
  if kind=='review' and delegated and value.get('outcome')=='approve' and (delegated.get('verdict')!='approve' or delegated.get('success') is not True):
   return {'outcome':'blocked','blocked':True,'passed':False,'candidate':s.get('candidate'),'reason':'Coordinator approval contradicts independent reviewer verdict','runtime':result}
  from .review_findings import validate as validate_findings
  try:validate_findings(value.get('findings', []))
  except ValueError as error:
   # Keep what the coordinator actually reported; a malformed finding must not
   # replace the real blocker with a schema message. Findings become legacy
   # strings, which remain valid in the persisted result.
   reported=finding_text(value.get('findings'))
   reason=f"{error}; coordinator reported outcome {value.get('outcome')!r}"+(': '+' | '.join(reported) if reported else '')
   return {'status':'blocked','outcome':'blocked','passed':False,'reason':reason,'findings':reported,'runtime':result}
  outcome=value.get('outcome')
  if outcome not in {'completed','correction','approve','request_changes','permission_required','scope_required','blocked'} or not isinstance(value.get('findings'),list) or not isinstance(value.get('test_results'),dict):
   value={'outcome':'blocked','findings':['Coordinator did not return the required task result.'],'test_results':{}}
  payload={'outcome':value['outcome'],'findings':value['findings'],'test_results':value['test_results'],'runtime':result}
  if kind=='implement':return {**payload,'status':value['outcome']}
  # Preserve the actual reported revision, including the common structured
  # test-results location. Never substitute the expected candidate if absent.
  revision=value.get('candidate_revision',value.get('test_results',{}).get('candidate_revision'))
  return {**payload,'passed':value['outcome']=='approve','blocked':value['outcome']=='blocked','candidate':revision}
