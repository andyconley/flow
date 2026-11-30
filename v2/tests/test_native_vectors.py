from pathlib import Path
import json,tempfile,unittest,os
from unittest.mock import patch
from poc import knowledge as k,native_enrichment as enrich

class NativeVectors(unittest.TestCase):
 def test_opt_in_changes_identity_without_probing_ollama(self):
  with tempfile.TemporaryDirectory() as folder,patch('poc.provider_policy.native_only',return_value=True),patch.object(k,'local_model_digest',side_effect=AssertionError('Ollama probe')):
   root=Path(folder);(root/'notes').mkdir();cfg={'python':'/fixture/python','cache':'/fixture/cache','model_digest':'old-local','model':'old','ollama':'http://127.0.0.1:11434'}
   k.write(root/'settings.json',cfg);before=k.fingerprint(root);self.assertFalse(k.vectors_enabled(root))
   k.write(root/'settings.json',{**cfg,'vectors_enabled':True});self.assertTrue(k.vectors_enabled(root));self.assertNotEqual(before,k.fingerprint(root))
 def test_native_vector_queries_use_existing_bm_worker_with_readonly_copy(self):
  with tempfile.TemporaryDirectory() as folder,patch('poc.provider_policy.native_knowledge',return_value=True),patch.dict(os.environ,FLOW_KNOWLEDGE_READONLY='1'):
   root=Path(folder);stage=root/'snapshot';(stage/'notes').mkdir(parents=True);(stage/'config').mkdir();(stage/'notes/a.md').write_text('Authored recovery guidance')
   k.write(root/'settings.json',{'vectors_enabled':True});k.write(stage/'receipt.json',{'audit':{'passed':True,'physical_vectors_verified':True}})
   def query(store,copy,action,text,mode,role):
    self.assertEqual(action,'query');self.assertEqual(mode,'vector');self.assertEqual(role,'sre');self.assertNotEqual(stage,copy);k.write(copy/'result.json',{'results':[{'title':'Recovery'}]})
   with patch.object(k,'snapshot',return_value=stage),patch.object(k,'worker_command',side_effect=query):self.assertEqual(k.query(root,'recovery','vector','sre')['results'][0]['title'],'Recovery')
 def test_vector_opt_in_does_not_claim_an_old_text_snapshot_is_vector_ready(self):
  with tempfile.TemporaryDirectory() as folder,patch('poc.provider_policy.native_knowledge',return_value=True),patch.dict(os.environ,FLOW_KNOWLEDGE_READONLY='1'):
   root=Path(folder);k.write(root/'settings.json',{'vectors_enabled':True})
   with patch.object(k,'vectors_ready',return_value=False),self.assertRaisesRegex(ValueError,'No audited vector snapshot'):
    k.query(root,'recovery','vector')
 def test_batched_enrichment_covers_large_corpus_once_and_reuses_cache(self):
  with tempfile.TemporaryDirectory() as folder:
   stage=Path(folder)/'generations/test';(stage/'notes').mkdir(parents=True)
   originals={}
   for number in range(90):
    text=f'---\ncard_id: flow:entry/sre/card-{number}\npermalink: card-{number}\nrole: sre\n---\n\nRecord the observed recovery conditions and preserve evidence before changing the system. Card {number}.\n'
    originals[f'{number}.md']=text;(stage/'notes'/f'{number}.md').write_text(text)
   calls=[]
   def runner(prompt,schema,where):
    self.assertLessEqual(len(prompt.encode()),180000);ids=json.loads(prompt.split('SOURCE_IDS:\n')[1].split('\nCARDS:')[0]);calls.extend(ids)
    return {'sources':[{'source_id':ident,'relationships':[]} for ident in ids]}
   result=enrich.enrich(stage,runner);self.assertEqual(len(calls),90);self.assertEqual(len(set(calls)),90);self.assertGreater(len(result['batches']),1)
   for name,text in originals.items():self.assertEqual(k.source((stage/'notes'/name).read_text()),text)
   self.assertEqual(enrich.enrich(stage,lambda *args:self.fail('cache miss'))['origin'],'validated-cache')
 def test_single_source_drops_optional_targets_before_refusing_batch(self):
  rows=[{'id':f'flow:entry/sre/card-{i}','role':'sre','title':str(i),'evidence':'shared recovery guidance '*1666} for i in range(5)]
  batches=enrich.batches(rows)
  self.assertEqual(sorted(r['id'] for sources,_,_ in batches for r in sources),[r['id'] for r in rows])
  self.assertTrue(all(len(prompt.encode())<=180000 for _,_,prompt in batches))
  singles=[(sources,scope,prompt) for sources,scope,prompt in batches if len(sources)==1]
  self.assertTrue(singles)
  for sources,scope,prompt in singles:
   self.assertEqual(len(scope),4)
   self.assertIn(sources[0],scope)
   self.assertIn(sources[0]['evidence'],prompt)
 def test_single_oversize_card_is_rejected_without_truncating_evidence(self):
  row={'id':'flow:entry/sre/huge','role':'sre','title':'Huge','evidence':'x'*181000}
  with self.assertRaisesRegex(ValueError,'One native enrichment source'):enrich.batches([row])
