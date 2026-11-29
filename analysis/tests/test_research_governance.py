"""Adversarial contract/runner tests using synthetic files, never biological data."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from lib.research_governance import (ResearchError, DOSSIER_SECTIONS, check_registry,
    contract_errors, execute, receipt_errors, sha256, within, GUIDE_SECTIONS, question_guide_errors,
    question_raster_errors)

REPO=Path(__file__).resolve().parents[2]


class GovernanceTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        def write(path,text):
            p=self.root/path; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(text,encoding='utf-8')
        self.write=write
        write('analysis/research/contract.schema.json',(REPO/'analysis/research/contract.schema.json').read_text())
        write('RESEARCH_QUESTIONS.md','### A1. A synthetic question\n')
        write('dossier.md','\n'.join('## '+s+'\n\nSynthetic test content describing a bounded scientific decision.\n' for s in DOSSIER_SECTIONS))
        write('evidence.md','Synthetic source context only.\n')
        write('input.txt','synthetic input\n')
        write('analysis/run.py','import pathlib,sys\npathlib.Path(sys.argv[1], "result.json").write_text("{}")\n')
        self.index={'questions':[{'id':'A1','card':'RESEARCH_QUESTIONS.md#a1','dossier':'dossier.md','evidence':['evidence.md']}],
                    'article_candidates':[],'contracts':[],'receipts':[],'infrastructure_paths':[]}
        self.guide_svg='RQ_Specified/A1/schematics/hypothesis_v1.svg'
        self.guide_xml='<svg xmlns="http://www.w3.org/2000/svg"><desc>Original hypothesis illustration.</desc></svg>'
        write(self.guide_svg,self.guide_xml)
        write('context.md','\n'.join('## '+s+'\n\nSynthetic documented comparison and limitation with a [primary source](https://example.org/paper).\n' for s in GUIDE_SECTIONS))
        write('README.md','![Illustration]('+self.guide_svg+')\n')
        hypothesis='Synthetic test content describing a bounded scientific decision.'
        self.index['question_guides']=[dict(question='A1',context='context.md',entrypoint='README.md',
            schematic=self.guide_svg,kind='qualitative_hypothesis',source_revision='a'*40,
            schematic_sha256=sha256(self.root/self.guide_svg),
            hypothesis_sha256=hashlib.sha256(hypothesis.encode()).hexdigest())]
        self.save_index()
        write('analysis/research/legacy_artifacts.json','{"artifacts": []}')
        template=json.loads((REPO/'analysis/research/contract.template.json').read_text())
        for key,value in template.items():
            if isinstance(value,str) and value.startswith('REPLACE:'):
                template[key]='Synthetic declared design with a meaningful decision and explicit limitation.'
        self.c=template
        self.c.update(analysis_id='A1.synthetic_v1',owner='A1',status='frozen',analysis_type='exploratory',
            biological_unit='Independent donor',unit_status='verified',precision_status='unknown',
            prior_outcome_exposure='exposed',evidence_refs=['evidence.md'],entrypoint='analysis/run.py',
            code=[{'path':'analysis/run.py','sha256':sha256(self.root/'analysis/run.py')}],
            inputs=[{'path':'input.txt','sha256':sha256(self.root/'input.txt'),'study_id':'synthetic-study',
                     'unit_ids':['synthetic-study/donor-1'],'role':'context','independence':'verified','exposure':'exposed'}],
            arguments=['{run_dir}'],expected_outputs=['result.json'])
    def save_index(self): self.write('analysis/research/registry.json',json.dumps(self.index))
    def freeze(self):
        if 'contract.json' not in self.index['contracts']:
            self.index['contracts'].append('contract.json')
            self.save_index()
        self.write('contract.json',json.dumps(self.c))
        subprocess.run(['git','init','-q',str(self.root)],check=True,capture_output=True)
        subprocess.run(['git','-C',str(self.root),'add','.'],check=True,capture_output=True)
        subprocess.run(['git','-C',str(self.root),'-c','user.name=Synthetic Test','-c','user.email=test@example.invalid','commit','-qm','fixture'],check=True,capture_output=True)
    def test_valid_exposed_exploration(self):
        self.assertEqual(contract_errors(self.root,self.c,check_inputs=True),[])
    def test_unknown_and_missing_fields_rejected(self):
        self.c['unexpected']='silently ignored?'; del self.c['strongest_rival']
        errors=contract_errors(self.root,self.c)
        self.assertTrue(any('unknown field' in e for e in errors))
        self.assertTrue(any('missing strongest_rival' in e for e in errors))
    def test_exposed_confirmation_rejected(self):
        self.c.update(analysis_type='confirmatory',precision_status='justified')
        self.assertTrue(any('unexposed' in e for e in contract_errors(self.root,self.c)))
    def test_unsupported_units_block_population_inference(self):
        self.c.update(unit_status='unknown',inference_scope='association')
        self.assertTrue(any('biological units' in e for e in contract_errors(self.root,self.c)))
    def test_external_validation_reuse_rejected(self):
        self.c['inputs'][0]['role']='discovery'
        other=copy.deepcopy(self.c['inputs'][0]); other.update(path='other.txt',role='validation')
        self.c['inputs'].append(other); self.c['validation_scope']='external'
        self.assertTrue(any('overlap' in e for e in contract_errors(self.root,self.c)))
    def test_external_subject_overlap_across_study_labels_rejected(self):
        self.c['inputs'][0]['role']='discovery'
        other=copy.deepcopy(self.c['inputs'][0]); other.update(path='other.txt',study_id='renamed-study',sha256='a'*64,role='validation')
        self.c['inputs'].append(other); self.c['validation_scope']='external'
        self.assertTrue(any('overlap' in e for e in contract_errors(self.root,self.c)))
    def test_causal_design_required(self):
        self.c.update(inference_scope='causal',design_identifiability='unknown')
        self.assertTrue(any('identification' in e for e in contract_errors(self.root,self.c)))
    def test_input_and_code_tampering_detected(self):
        self.write('input.txt','different input'); self.write('analysis/run.py','changed code')
        self.assertEqual(sum('Hash mismatch' in e for e in contract_errors(self.root,self.c,check_inputs=True)),2)
    def test_traversal_rejected(self):
        for path in ('../outside','/absolute','C:/absolute','a\\b'):
            with self.assertRaises(ResearchError): within(self.root,path,exists=False)
    def test_unavailable_input_still_requires_safe_path(self):
        self.c['inputs'][0]['path']='../private-input'
        self.assertTrue(any('Unsafe path' in e for e in contract_errors(self.root,self.c)))
    def test_output_routing_required(self):
        self.c['arguments']=[]
        self.assertTrue(any('route outputs' in e for e in contract_errors(self.root,self.c)))
    def test_malformed_contract_fails_before_execution(self):
        self.c['code']='not an asset list'
        self.write('contract.json',json.dumps(self.c))
        with self.assertRaisesRegex(ResearchError,'expected array'): execute(self.root,'contract.json','bad')
    def test_amendment_must_have_distinct_id(self):
        self.write('predecessor.json',json.dumps(self.c)); self.c['amendment_of']='predecessor.json'
        self.assertTrue(any('new analysis ID' in e for e in contract_errors(self.root,self.c)))
    def test_draft_cannot_run(self):
        self.c['status']='draft'; self.freeze()
        with self.assertRaisesRegex(ResearchError,'frozen'): execute(self.root,'contract.json','draft')
    def test_uncommitted_contract_cannot_run(self):
        self.freeze(); self.c['decision']='A changed decision after the prior freeze must be committed.'
        self.write('contract.json',json.dumps(self.c))
        with self.assertRaisesRegex(ResearchError,'Freeze'): execute(self.root,'contract.json','changed')
    def test_unregistered_contract_cannot_run(self):
        self.freeze(); self.index['contracts']=[]; self.save_index()
        with self.assertRaisesRegex(ResearchError,'registered'): execute(self.root,'contract.json','unregistered')
    def test_frozen_contract_amendment_requires_new_path(self):
        self.freeze(); self.c['decision']='A different decision after exposure must use a versioned amendment.'
        self.write('contract.json',json.dumps(self.c))
        self.assertTrue(any('Frozen contracts changed' in e for e in check_registry(self.root,base='HEAD')))
    def test_prior_contract_cannot_be_deregistered(self):
        self.freeze(); self.index['contracts']=[]; self.save_index()
        self.assertTrue(any('cannot be removed' in e for e in check_registry(self.root,base='HEAD')))
    def test_runner_receipt_overwrite_and_output_integrity(self):
        self.freeze(); receipt=execute(self.root,'contract.json','synthetic-v1')
        rel=receipt.relative_to(self.root).as_posix()
        self.assertEqual(receipt_errors(self.root,rel),[])
        self.assertEqual(json.loads(receipt.read_text())['scientific_acceptance'],'not_assessed')
        with self.assertRaisesRegex(ResearchError,'already exists'): execute(self.root,'contract.json','synthetic-v1')
        (receipt.parent/'result.json').write_text('changed')
        self.assertTrue(any('hash mismatch' in e for e in receipt_errors(self.root,rel)))
    def test_receipt_records_portable_command_without_local_paths(self):
        self.freeze(); receipt=execute(self.root,'contract.json','portable-v1')
        record=json.loads(receipt.read_text())
        self.assertEqual(record['argv_format'],'repository_relative')
        self.assertEqual(record['argv'], ['python','analysis/run.py',
            'analysis/research/runs/portable-v1'])
        self.assertNotIn(str(self.root),json.dumps(record))
        self.assertNotIn(sys.executable,json.dumps(record))
        self.assertEqual(receipt_errors(self.root,receipt.relative_to(self.root).as_posix()),[])
    def test_missing_expected_output_leaves_failed_receipt(self):
        self.c['expected_outputs']=['missing.json']; self.freeze()
        with self.assertRaises(ResearchError): execute(self.root,'contract.json','missing')
        record=json.loads((self.root/'analysis/research/runs/missing/receipt.json').read_text())
        self.assertEqual(record['status'],'execution_failed')
    def test_nonzero_process_leaves_failed_receipt(self):
        self.write('analysis/run.py','raise SystemExit(3)\n')
        self.c['code'][0]['sha256']=sha256(self.root/'analysis/run.py'); self.freeze()
        with self.assertRaises(ResearchError): execute(self.root,'contract.json','failed')
        record=json.loads((self.root/'analysis/research/runs/failed/receipt.json').read_text())
        self.assertEqual(record['exit_code'],3)
    def test_registry_does_not_accept_empty_dossier(self):
        self.write('dossier.md','## Biological problem\nTBD\n')
        self.assertTrue(any('dossier section' in e for e in check_registry(self.root)))
    def test_duplicate_question_id_rejected(self):
        self.index['questions'].append(copy.deepcopy(self.index['questions'][0])); self.save_index()
        self.assertTrue(any('duplicates' in e for e in check_registry(self.root)))
    def test_new_scientific_code_requires_registration(self):
        self.freeze(); self.write('analysis/unregistered.py','print(1)\n')
        self.assertTrue(any('Unregistered scientific asset' in e for e in check_registry(self.root,base='HEAD')))

    def register_test_table(self):
        path = 'analysis/source/observations.tsv'
        self.write('.gitattributes', 'analysis/source/*.tsv -text\n')
        self.write(path, 'sample\tvalue\nA\t1\n')
        self.c['inputs'][0].update(path=path, sha256=sha256(self.root/path))
        subprocess.run(['git', 'init', '-q', str(self.root)], check=True)
        subprocess.run(['git', '-C', str(self.root), '-c', 'user.name=Test',
                        '-c', 'user.email=test@example.invalid', 'commit', '--allow-empty',
                        '-qm', 'base'], check=True)
        self.freeze()
        receipt = execute(self.root, 'contract.json', 'source-v1').relative_to(self.root).as_posix()
        self.index['receipts'].append(receipt)
        self.index['frozen_source_tables'] = {path: receipt}
        self.save_index()
        return path, receipt

    def test_explicit_source_table_registration_and_byte_integrity(self):
        path, receipt = self.register_test_table()
        # The fixture's unrelated synthetic guide/code are outside this assertion.
        errors = check_registry(self.root, base='HEAD^')
        self.assertFalse(any(path in error or 'Frozen source table' in error for error in errors), errors)
        self.index['frozen_source_tables'] = {}
        self.save_index()
        self.assertIn(f'Unregistered scientific asset change: {path}', check_registry(self.root, base='HEAD^'))
        self.index['frozen_source_tables'] = {path: receipt}
        self.save_index()
        self.write(path, 'sample\tvalue\nA\t2\n')
        self.assertTrue(any('bytes changed' in e for e in check_registry(self.root)))
        (self.root/path).unlink()
        self.assertTrue(any(f'Frozen source table {path}' in e for e in check_registry(self.root)))

    def test_source_registration_requires_original_execution_and_cannot_be_removed(self):
        path, receipt = self.register_test_table()
        self.freeze()  # Preserve the registration as the comparison base.
        self.index['frozen_source_tables'][path] = 'absent-receipt.json'
        self.save_index()
        errors = check_registry(self.root, base='HEAD')
        self.assertTrue(any('receipt is not registered' in e for e in errors))
        self.assertTrue(any('registration changed' in e for e in errors))
        self.index['frozen_source_tables'] = {}
        self.save_index()
        self.assertTrue(any('registration changed' in e for e in check_registry(self.root, base='HEAD')))
        self.index['frozen_source_tables'] = {path: receipt}
        self.save_index()
        record = json.loads((self.root/receipt).read_bytes())
        record['git_commit'] = subprocess.check_output(
            ['git', '-C', str(self.root), 'rev-parse', 'HEAD~2'], text=True).strip()
        self.write(receipt, json.dumps(record))
        self.assertTrue(any(f'Frozen source table {path}' in e for e in check_registry(self.root)))

    def test_historical_artifact_change_detected(self):
        self.write('analysis/research/legacy_artifacts.json',json.dumps({'artifacts':[{'path':'input.txt','sha256':sha256(self.root/'input.txt')}]}))
        self.write('input.txt','modified')
        self.assertTrue(any('Historical artifact changed' in e for e in check_registry(self.root)))


    def test_valid_question_guide(self):
        errors, assets=question_guide_errors(self.root,self.index)
        self.assertEqual(errors,[])
        self.assertEqual(assets,{self.guide_svg})
    def test_missing_duplicate_and_extra_guides_rejected(self):
        for guides in (None,[],self.index['question_guides']*2,[dict(self.index['question_guides'][0],question='A99')]):
            with self.subTest(guides=guides):
                altered=copy.deepcopy(self.index); altered['question_guides']=guides
                self.assertTrue(question_guide_errors(self.root,altered)[0])

    def test_repository_rename_accepts_current_and_historical_source_links(self):
        for repository in ('ravel', 'scRNA_seq'):
            with self.subTest(repository=repository):
                url=f'https://github.com/xorca0711/{repository}/blob/{"a" * 40}/README.md'
                self.write(self.guide_svg,self.guide_xml.replace('</svg>',f'<a href="{url}"><text>Source</text></a></svg>'))
                self.index['question_guides'][0]['schematic_sha256']=sha256(self.root/self.guide_svg)
                self.assertEqual(question_guide_errors(self.root,self.index)[0],[])

    def test_repository_rename_does_not_accept_other_source_locations(self):
        for prefix in ('https://github.com/other/ravel/blob/',
                       'https://github.com/xorca0711/ravel-copy/blob/',
                       'https://github.com/xorca0711/scRNA_seq-copy/blob/',
                       'https://github.com/xorca0711/ravel/issues/',
                       'http://github.com/xorca0711/ravel/blob/',
                       'https://github.com.evil.example/xorca0711/ravel/blob/'):
            with self.subTest(prefix=prefix):
                self.write(self.guide_svg,self.guide_xml.replace('</svg>',f'<a href="{prefix}{"a" * 40}/README.md"><text>Source</text></a></svg>'))
                self.index['question_guides'][0]['schematic_sha256']=sha256(self.root/self.guide_svg)
                self.assertTrue(any('SVG links' in e for e in question_guide_errors(self.root,self.index)[0]))
    def test_missing_context_and_embed_rejected(self):
        self.write('context.md','An incomplete reading note.')
        self.assertTrue(any('context section' in e for e in question_guide_errors(self.root,self.index)[0]))
        self.write('context.md','\n'.join('## '+s+'\n\nComplete synthetic context with [primary](https://example.org/paper).\n' for s in GUIDE_SECTIONS))
        self.write('README.md','Missing figure.')
        self.assertTrue(any('embed' in e for e in question_guide_errors(self.root,self.index)[0]))
    def test_changed_hypothesis_and_svg_rejected(self):
        original=(self.root/'dossier.md').read_text()
        self.write('dossier.md',original.replace('## Working hypothesis\n','## Working hypothesis\n\nA newly changed hypothesis. '))
        self.assertTrue(any('hypothesis changed' in e for e in question_guide_errors(self.root,self.index)[0]))
        self.write('dossier.md',original); self.write(self.guide_svg,self.guide_xml+' ')
        self.assertTrue(any('hash mismatch' in e for e in question_guide_errors(self.root,self.index)[0]))
    def test_code_cannot_be_registered_as_illustration(self):
        self.index['question_guides'][0]['schematic']='analysis/run.py'
        self.assertTrue(any('SVG' in e for e in question_guide_errors(self.root,self.index)[0]))
    def test_active_svg_and_external_content_rejected(self):
        for fragment in ('<script>alert(1)</script>','<image href="https://example.org/x.png"/>',
                         '<rect onclick="alert(1)"/>','<a href="javascript:alert(1)"/>',
                         '<rect style="fill:red"/>'):
            with self.subTest(fragment=fragment):
                self.write(self.guide_svg,self.guide_xml.replace('</svg>',fragment+'</svg>'))
                self.index['question_guides'][0]['schematic_sha256']=sha256(self.root/self.guide_svg)
                self.assertTrue(question_guide_errors(self.root,self.index)[0])
    def test_old_illustration_cannot_be_rewritten_with_new_hash(self):
        self.freeze(); self.write(self.guide_svg,self.guide_xml+' ')
        self.index['question_guides'][0]['schematic_sha256']=sha256(self.root/self.guide_svg)
        self.save_index()
        self.assertTrue(any('Prior illustration changed' in e for e in check_registry(self.root,base='HEAD')))
    def test_guide_registration_does_not_allow_other_scientific_assets(self):
        self.freeze(); self.write('RQ_Specified/A1/unregistered.csv','result,1\n')
        self.assertTrue(any('Unregistered scientific asset' in e for e in check_registry(self.root,base='HEAD')))

    def add_raster_preview(self):
        import struct
        import zlib
        def chunk(kind, data):
            return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind+data) & 0xffffffff)
        self.png_chunk = chunk
        png = (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB',1,1,8,2,0,0,0)) +
               chunk(b'IDAT', zlib.compress(b'\0\0\0\0')) + chunk(b'IEND', b''))
        image = 'RQ_Specified/A1/schematics/preview_v1.png'
        prompt = 'RQ_Specified/A1/schematics/preview_v1.prompt.txt'
        (self.root/image).write_bytes(png)
        self.write(prompt, 'Synthetic qualitative drawing prompt.\n')
        self.write('preview_review.md','| A1 | Actual-image editorial review; not scientific acceptance. |\n')
        for page in ('README.md','context.md'):
            self.write(page,(self.root/page).read_text().replace('![Illustration]('+self.guide_svg+')\n','')+f'\n![Matte preview]({image})\n')
        g = self.index['question_guides'][0]
        p = dict(question='A1',kind='qualitative_raster_illustration',image=image,image_sha256=sha256(self.root/image),
                 source_schematic=g['schematic'],source_schematic_sha256=g['schematic_sha256'],
                 hypothesis_sha256=g['hypothesis_sha256'],source_revision='a'*40,prompt=prompt,
                 prompt_sha256=hashlib.sha256((self.root/prompt).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),review_record='preview_review.md')
        self.index['question_raster_provenance']=[p]
        g.update(schematic=image,schematic_sha256=p['image_sha256'])
        return p

    def test_primary_raster_replaces_display_but_requires_provenance(self):
        p=self.add_raster_preview()
        self.assertEqual(question_guide_errors(self.root,self.index),([],{p['image'],self.guide_svg}))
        self.assertTrue((self.root/self.guide_svg).is_file())
        self.assertNotIn(self.guide_svg,(self.root/'README.md').read_text())
        self.assertTrue(question_raster_errors(self.root,self.index,set())[0])
        self.index.pop('question_raster_provenance')
        self.assertTrue(any('missing' in e for e in question_guide_errors(self.root,self.index)[0]))

    def test_raster_preview_source_kind_and_schema_mismatches_rejected(self):
        p=self.add_raster_preview()
        for key,value in [('kind','measured_result'),('source_schematic','other.svg'),
                          ('source_schematic_sha256','b'*64),('hypothesis_sha256','b'*64),
                          ('source_revision','main'),('image_sha256','b'*64),('prompt_sha256','b'*64),
                          ('unexpected','field'),('question','A99')]:
            with self.subTest(key=key):
                altered=copy.deepcopy(self.index); altered['question_raster_provenance'][0][key]=value
                self.assertTrue(question_raster_errors(self.root,altered,{p['image']})[0])
        self.index['question_raster_provenance']=[p,p]
        self.assertTrue(any('duplicate' in e for e in question_raster_errors(self.root,self.index,{p['image']})[0]))

    def test_raster_preview_requires_review_and_both_embeds(self):
        p=self.add_raster_preview()
        self.write('preview_review.md','No per-question review.')
        self.assertTrue(any('review locator' in e for e in question_raster_errors(self.root,self.index,{p['image']})[0]))
        self.write('preview_review.md','| A1 | Reviewed qualitative draft. |')
        for page in ('README.md','context.md'):
            original=(self.root/page).read_text()
            self.write(page,original.replace('![Matte preview]','[Not embedded]'))
            self.assertTrue(any('embed' in e for e in question_raster_errors(self.root,self.index,{p['image']})[0]))
            self.write(page,original)

    def test_animated_corrupt_and_disguised_raster_previews_rejected(self):
        p=self.add_raster_preview(); original=(self.root/p['image']).read_bytes()
        variants=[b'print("not an image")',original[:-2],original+b'trailing',
                  original[:33]+self.png_chunk(b'acTL',b'\0'*8)+original[33:],
                  original[:30]+b'bad'+original[33:]]
        for data in variants:
            with self.subTest(data_length=len(data)):
                (self.root/p['image']).write_bytes(data); p['image_sha256']=sha256(self.root/p['image'])
                self.index['question_guides'][0]['schematic_sha256']=p['image_sha256']
                self.assertTrue(question_raster_errors(self.root,self.index,{p['image']})[0])

    def test_raster_cannot_register_code_or_asset_outside_owner(self):
        p=self.add_raster_preview()
        for path in ('analysis/run.py','elsewhere.png','../escape.png'):
            altered=copy.deepcopy(self.index); altered['question_raster_provenance'][0]['image']=path
            self.assertTrue(question_raster_errors(self.root,altered,{p['image']})[0])

    def test_retained_raster_source_must_remain_inert_svg(self):
        p=self.add_raster_preview()
        self.write(self.guide_svg,self.guide_xml.replace('</svg>','<script>active</script></svg>'))
        p['source_schematic_sha256']=sha256(self.root/self.guide_svg)
        self.assertTrue(any('non-illustration' in e for e in question_raster_errors(self.root,self.index,{p['image']})[0]))

    def test_preview_does_not_allow_unregistered_scientific_assets(self):
        self.add_raster_preview(); self.save_index(); self.freeze()
        self.write('RQ_Specified/A1/undeclared.png','unregistered picture')
        self.assertTrue(any('Unregistered scientific asset' in e for e in check_registry(self.root,base='HEAD')))

    def test_prior_raster_and_prompt_cannot_be_rewritten_with_new_hash(self):
        p=self.add_raster_preview(); self.save_index(); self.freeze()
        self.write(p['prompt'],'Changed prompt.\n'); p['prompt_sha256']=sha256(self.root/p['prompt'])
        (self.root/p['image']).write_bytes((self.root/p['image']).read_bytes()+b'changed')
        p['image_sha256']=sha256(self.root/p['image']); self.save_index()
        errors=check_registry(self.root,base='HEAD')
        self.assertTrue(any('Prior raster preview changed' in e for e in errors))
        self.assertTrue(any('Prior raster prompt changed' in e for e in errors))

    def test_prompt_line_endings_are_portable(self):
        p=self.add_raster_preview()
        (self.root/p['prompt']).write_bytes((self.root/p['prompt']).read_bytes().replace(b'\r\n',b'\n').replace(b'\n',b'\r\n'))
        self.assertEqual(question_raster_errors(self.root,self.index,{p['image']})[0],[])


class CanonicalSequenceTests(unittest.TestCase):
    def test_layout_rejects_missing_duplicate_reordered_and_unregistered_ids(self):
        sys.path.insert(0, str(REPO))
        self.addCleanup(sys.path.remove, str(REPO))
        from analysis.lib.research_layout import check_research_layout

        class SequenceChecked(Exception):
            pass

        class SequenceResult:
            # Exercise the real layout entrypoint, then stop before unrelated
            # historical-archive checks that need the full repository fixture.
            def equal(self, actual, expected, label):
                self.label = label
                self.passed = actual == expected
                raise SequenceChecked

        canonical = [f'A{i}' for i in range(37)]
        reordered = canonical.copy()
        reordered[28], reordered[29] = reordered[29], reordered[28]
        cases = {
            'registered_sequence': (canonical, True),
            'missing_new_question': ([q for q in canonical if q != 'A29'], False),
            'missing_a31': ([q for q in canonical if q != 'A31'], False),
            'missing_a32': ([q for q in canonical if q != 'A32'], False),
            'missing_a33': ([q for q in canonical if q != 'A33'], False),
            'missing_a34': ([q for q in canonical if q != 'A34'], False),
            'missing_a35': ([q for q in canonical if q != 'A35'], False),
            'missing_a36': (canonical[:-1], False),
            'duplicate_new_question': (canonical[:29] + ['A28'] + canonical[29:], False),
            'reordered_new_questions': (reordered, False),
            'unregistered_question': (canonical + ['A37'], False),
            'missing_historical_question': (canonical[1:], False),
        }
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, (ids, accepted) in cases.items():
                with self.subTest(case=name):
                    (root / 'RESEARCH_QUESTIONS.md').write_text(
                        ''.join(f'### {qid}. Synthetic question\n' for qid in ids),
                        encoding='utf-8')
                    result = SequenceResult()
                    with self.assertRaises(SequenceChecked):
                        check_research_layout(root, result)
                    self.assertEqual(result.label, 'canonical question sequence')
                    self.assertEqual(result.passed, accepted)


if __name__=='__main__': unittest.main()
