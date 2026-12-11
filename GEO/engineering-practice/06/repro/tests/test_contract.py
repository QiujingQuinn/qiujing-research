import copy
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate import validate, ContractError, ratio, CORE, plan_digest
BASE = Path(__file__).resolve().parents[1]

class ContractTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'bundle'
        shutil.copytree(BASE, self.root, ignore=shutil.ignore_patterns('__pycache__','.venv'))
        self.p = self.root/'dataset.json'
        self.data = json.loads(self.p.read_text())
    def rehash(self):
        m=self.root/'manifest.sha256'
        paths=CORE|{r['raw_path'] for r in self.data['runs']+self.data['sources'] if r['raw_path'] is not None}
        m.write_text(''.join(f'{hashlib.sha256((self.root/p).read_bytes()).hexdigest()}  {p}\n' for p in sorted(paths)))
    def save(self):
        self.p.write_text(json.dumps(self.data),encoding='utf-8');self.rehash()
    def bad(self, mutate, pattern):
        mutate(self.data);self.save()
        with self.assertRaisesRegex(ContractError,pattern): validate(self.root)
    def test_fixed(self): self.assertEqual(validate(self.root),json.loads((self.root/'expected-summary.json').read_text()))
    def test_zero_denominator(self): self.assertIsNone(ratio(0,0)['value'])
    def test_tamper(self):
        (self.root/'raw/run-1.txt').write_text('tampered')
        with self.assertRaisesRegex(ContractError,'hash mismatch'): validate(self.root)
    def test_manifest_missing_core(self):
        m=self.root/'manifest.sha256';m.write_text('\n'.join(x for x in m.read_text().splitlines() if not x.endswith('  dataset.json'))+'\n')
        with self.assertRaisesRegex(ContractError,'core manifest'): validate(self.root)
    def test_manifest_duplicate(self):
        m=self.root/'manifest.sha256';s=m.read_text();m.write_text(s+s.splitlines()[0]+'\n')
        with self.assertRaisesRegex(ContractError,'duplicate/self'): validate(self.root)
    def test_path_traversal(self):
        m=self.root/'manifest.sha256';m.write_text(m.read_text()+'0'*64+'  ../escape.txt\n')
        with self.assertRaisesRegex(ContractError,'unsafe path'): validate(self.root)
    def test_symlink(self):
        p=self.root/'raw/run-1.txt';p.unlink();p.symlink_to(BASE/'raw/run-1.txt')
        with self.assertRaisesRegex(ContractError,'symlink'): validate(self.root)
    def test_missing_slot(self): self.bad(lambda d:d['runs'].pop(),'terminal record')
    def test_joint_deletion_without_anchor(self):
        self.data['slots'].pop(); self.data['runs'].pop(); self.save()
        self.assertEqual(validate(self.root)['planned'], 7)
    def test_joint_deletion_with_anchor(self):
        anchor = plan_digest(self.data)
        self.data['slots'].pop(); self.data['runs'].pop(); self.save()
        with self.assertRaisesRegex(ContractError,'external plan digest mismatch'):
            validate(self.root, anchor)
    def test_unchanged_plan_anchor(self):
        self.assertEqual(validate(self.root, plan_digest(self.data))['planned'], 8)
    def test_duplicate_slot(self): self.bad(lambda d:d['runs'][1].update(slot_id='S1'),'duplicate key')
    def test_duplicate_replicate(self): self.bad(lambda d:d['slots'][1].update(replicate_id=1),'duplicate key')
    def test_unknown_query(self): self.bad(lambda d:d['slots'][0].update(query_version='2.0.0'),'dangling slot')
    def test_unknown_condition(self): self.bad(lambda d:d['slots'][0].update(condition_id='C9'),'dangling slot')
    def test_window(self): self.bad(lambda d:d['runs'][0].update(timestamp=d['window_end']),'out-of-window')
    def test_schema_wrong_status(self): self.bad(lambda d:d['runs'][0].update(run_status='done'),'not one of')
    def test_missing_success_raw(self): self.bad(lambda d:d['runs'][0].update(raw_path=None),'success requires')
    def test_zero_raw_required(self): self.bad(lambda d:d['runs'][4].update(raw_path=None),'zero result/refusal')
    def test_not_run_time(self): self.bad(lambda d:d['runs'][-1].update(timestamp=d['window_start']),'unattempted slot')
    def test_failure_reason(self): self.bad(lambda d:d['runs'][6].update(failure_reason=None),'non-success requires')
    def test_missing_annotation(self): self.bad(lambda d:d['annotations'].pop(),'explicit mention annotation')
    def test_duplicate_annotation(self): self.bad(lambda d:d['annotations'][1].update(run_id='R1'),'duplicate key')
    def test_annotation_version(self): self.bad(lambda d:d['annotations'][0].update(annotation_version='2.0.0'),'annotation version mismatch')
    def test_citation_dangling(self): self.bad(lambda d:d['citations'][0].update(evidence_version='2.0.0'),'snapshot missing')
    def test_link_cross_run(self): self.bad(lambda d:d['claim_evidence_links'][0].update(run_id='R2'),'inconsistent claim/evidence edge')
    def test_claim_span(self): self.bad(lambda d:d['claim_evidence_links'][0].update(answer_claim_text='not in answer'),'exact raw text span')
    def test_expired_gold(self): self.bad(lambda d:d['gold_snapshots'][0].update(valid_to='2026-12-01T00:00:30Z'),'gold not effective')
    def test_gold_unpinned(self): self.bad(lambda d:d['slots'][0].update(gold_snapshot_ids=[]),'gold not pinned')
    def test_unavailable_source(self): self.bad(lambda d:d['sources'][0].update(raw_path=None),'unknown support')
    def test_synthetic_misclassification(self): self.bad(lambda d:d['conditions'][0].update(interface='native'),'interface/evidence kind')
    def test_unexpected_member(self): self.bad(lambda d:d.update(private_note='not allowed'),'Additional properties')
    def test_all_unknown(self):
        for a in self.data['annotations']:a['mention']='unknown'
        self.save();r=validate(self.root)
        self.assertIsNone(r['conditional_mention_rate']['value']);self.assertEqual(r['known_label_coverage']['value'],0)
    def test_duplicate_json_member(self):
        self.p.write_text('{"study_id":"a","study_id":"b"}')
        self.rehash()
        with self.assertRaisesRegex(ContractError,'duplicate JSON member'): validate(self.root)
    def test_unknown_offset(self): self.bad(lambda d:d['runs'][0].update(timestamp='2026-12-01T00:01:00-00:00'),'unknown UTC offset')
    def test_invalid_timestamp(self): self.bad(lambda d:d['runs'][0].update(timestamp='2026-02-30T00:01:00Z'),'invalid timestamp')
    def test_invalid_offset_minutes(self): self.bad(lambda d:d['runs'][0].update(timestamp='2026-12-01T00:01:00+00:99'),'timestamp must include UTC offset')
    def test_non_http_url(self): self.bad(lambda d:d['sources'][0].update(source_url='ftp://example.invalid/warranty'),'invalid HTTP')
    def test_cli(self):
        p=subprocess.run([sys.executable,str(BASE/'validate.py'),'--bundle',str(self.root),'--check-expected'],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stderr)
        (self.root/'raw/run-1.txt').write_text('tampered')
        p=subprocess.run([sys.executable,str(BASE/'validate.py'),'--bundle',str(self.root)],capture_output=True,text=True)
        self.assertEqual(p.returncode,1,p.stderr)

if __name__=='__main__': unittest.main()
