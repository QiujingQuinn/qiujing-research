"""Local reference implementation, not a truth checker or collection tool."""
import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit
from jsonschema import Draft202012Validator

CORE = {'dataset.json', 'schema/dataset.schema.json', 'validate.py',
        'requirements.txt', 'expected-summary.json', 'tests/test_contract.py',
        'README.md', 'protocol.md'}
STATUSES = ('success', 'zero_result', 'refusal', 'timeout', 'error', 'inaccessible', 'not_run')

class ContractError(ValueError):
    pass

def require(ok, message):
    if not ok:
        raise ContractError(message)

def unique_json(pairs):
    out = {}
    for k, v in pairs:
        require(k not in out, f'duplicate JSON member: {k}')
        out[k] = v
    return out

def load_json(path):
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique_json,
                      parse_constant=lambda s: (_ for _ in ()).throw(ContractError(f'non-JSON number: {s}')))

def safe_file(root, name):
    require(isinstance(name, str) and re.fullmatch(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*', name), f'invalid path: {name}')
    parts = PurePosixPath(name).parts
    require(all(p not in ('.', '..') for p in name.split('/')), f'unsafe path: {name}')
    p = root
    for part in parts:
        p = p / part
        require(not p.is_symlink(), f'symlink: {name}')
    require(p.is_file() and p.resolve().is_relative_to(root.resolve()), f'missing or unsafe file: {name}')
    return p

def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def verify_manifest(root):
    entries = {}
    for line in safe_file(root, 'manifest.sha256').read_text(encoding='utf-8').splitlines():
        m = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        require(m is not None, 'malformed manifest line')
        sha, name = m.groups()
        require(name not in entries and name != 'manifest.sha256', f'duplicate/self manifest entry: {name}')
        require(digest(safe_file(root, name)) == sha, f'hash mismatch: {name}')
        entries[name] = sha
    require(CORE <= entries.keys(), 'core manifest entries missing')
    return set(entries)

def indexed(rows, *fields):
    out = {}
    for row in rows:
        key = tuple(row[f] for f in fields)
        if len(key) == 1:
            key = key[0]
        require(key not in out, f'duplicate key {fields}: {key}')
        out[key] = row
    return out

def dt(s):
    require(isinstance(s, str) and re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-](?:[01]\d|2[0-3]):[0-5]\d)', s), 'timestamp must include UTC offset')
    require(not s.endswith('-00:00'), 'unknown UTC offset is not permitted in this profile')
    try:
        return datetime.fromisoformat(s.replace('Z', '+00:00'))
    except ValueError as exc:
        raise ContractError(f'invalid timestamp: {s}') from exc

def http_url(s):
    u = urlsplit(s)
    require(u.scheme in ('https', 'http') and u.hostname and not u.username and not u.password and not any(c.isspace() for c in s), 'invalid HTTP(S) evidence URL')

def ratio(n, d):
    return {'numerator': n, 'denominator': d, 'value': n/d if d else None}

PLAN_FIELDS = ('study_id', 'schema_version', 'protocol_version', 'window_start',
               'window_end', 'queries', 'conditions', 'slots', 'gold_snapshots')

def plan_digest(data):
    # Profile-specific serialization, not RFC 8785 or a timestamp/signature.
    payload = {k: data[k] for k in PLAN_FIELDS}
    return hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=True,
                         separators=(',', ':'), allow_nan=False).encode('utf-8')).hexdigest()

def validate(root, expected_plan_sha256=None):
    root = Path(root)
    manifested = verify_manifest(root)
    schema = load_json(safe_file(root, 'schema/dataset.schema.json'))
    Draft202012Validator.check_schema(schema)
    data = load_json(safe_file(root, 'dataset.json'))
    errors = sorted(Draft202012Validator(schema).iter_errors(data), key=lambda e: str(list(e.absolute_path)))
    require(not errors, '; '.join(f'{list(e.absolute_path)}: {e.message}' for e in errors[:8]))
    if expected_plan_sha256 is not None:
        require(re.fullmatch(r'[0-9a-f]{64}', expected_plan_sha256) is not None, 'invalid external plan digest')
        require(plan_digest(data) == expected_plan_sha256, 'external plan digest mismatch')
    queries = indexed(data['queries'], 'query_id', 'query_version')
    conditions = indexed(data['conditions'], 'condition_id')
    slots = indexed(data['slots'], 'slot_id')
    indexed(data['slots'], 'query_id', 'query_version', 'condition_id', 'replicate_id')
    runs = indexed(data['runs'], 'run_id')
    byslot = indexed(data['runs'], 'slot_id')
    gold = indexed(data['gold_snapshots'], 'gold_snapshot_id')
    sources = indexed(data['sources'], 'evidence_id', 'evidence_version')
    citations = indexed(data['citations'], 'citation_id')
    indexed(data['annotations'], 'annotation_id')
    ann = indexed(data['annotations'], 'run_id')
    indexed(data['claim_evidence_links'], 'link_id')
    indexed(data['claim_evidence_links'], 'run_id', 'citation_id', 'gold_snapshot_id', 'answer_claim_text')
    require(set(byslot) == set(slots), 'every planned slot must have exactly one terminal record')
    start, end = dt(data['window_start']), dt(data['window_end'])
    require(start < end, 'invalid collection window')
    require((data['evidence_kind'] == 'synthetic') == (data['disclosure_scope'] == 'synthetic'), 'synthetic scope mismatch')
    for c in conditions.values():
        require((c['interface'] == 'synthetic') == (data['evidence_kind'] == 'synthetic'), 'interface/evidence kind mismatch')
    raw = set()
    def raw_ref(p):
        if p is not None:
            require(p in manifested, f'unmanifested raw reference: {p}')
            require(safe_file(root, p).read_text(encoding='utf-8').strip(), f'empty raw artifact: {p}')
            raw.add(p)
    for slot in slots.values():
        q = queries.get((slot['query_id'], slot['query_version']))
        c = conditions.get(slot['condition_id'])
        require(q is not None and c is not None, 'dangling slot query or condition')
        require(q['language'] == c['language'], 'query/condition language mismatch')
        require(all(k in gold and gold[k]['entity_id'] == q['target_entity_id'] for k in slot['gold_snapshot_ids']), 'slot gold reference missing or wrong target')
    for r in runs.values():
        status = r['run_status']
        if status == 'not_run':
            require(r['timestamp'] is None and r['raw_path'] is None, 'unattempted slot has observation')
        else:
            require(r['timestamp'] is not None and start <= dt(r['timestamp']) < end, 'missing/out-of-window attempt timestamp')
        if status != 'not_run':
            for k in slots[r['slot_id']]['gold_snapshot_ids']:
                g = gold[k]; t = dt(r['timestamp'])
                require(dt(g['valid_from']) <= t and (g['valid_to'] is None or t < dt(g['valid_to'])), 'slot gold not effective at run time')
        if status == 'success':
            require(r['raw_path'] is not None and r['failure_reason'] is None, 'success requires raw answer and no failure reason')
        else:
            require(r['failure_reason'] is not None and r['failure_reason'].strip(), 'non-success requires reason')
        if status in ('zero_result', 'refusal'):
            require(r['raw_path'] is not None, 'visible zero result/refusal requires raw artifact')
        raw_ref(r['raw_path'])
    for g in gold.values():
        dt(g['valid_from'])
        require(g['valid_to'] is None or dt(g['valid_from']) < dt(g['valid_to']), 'invalid gold validity interval')
    for e in sources.values():
        http_url(e['source_url']); dt(e['retrieved_at'])
        if data['evidence_kind'] == 'synthetic':
            require(e['access_scope'] == e['disclosure_scope'] == 'synthetic', 'synthetic source misclassified')
        else:
            require(e['access_scope'] != 'synthetic' and e['disclosure_scope'] != 'synthetic', 'synthetic source in observation bundle')
        if data['disclosure_scope'] == 'public':
            require(e['raw_path'] is None or (e['disclosure_scope'] == 'public' and e['access_scope'] == 'public'), 'restricted raw source in public bundle')
        raw_ref(e['raw_path'])
    for c in citations.values():
        http_url(c['displayed_url'])
        require(c['run_id'] in runs and runs[c['run_id']]['run_status'] == 'success', 'citation not attached to successful run')
        k = (c['evidence_id'], c['evidence_version'])
        require(k == (None, None) or k in sources, 'citation snapshot missing or incomplete key')
    require(set(ann) == {k for k,r in runs.items() if r['run_status']=='success'}, 'one explicit mention annotation required per successful run')
    for a in ann.values():
        require(a['reason'].strip(), 'empty annotation rationale')
        require(a['annotation_version'] == data['annotation_version'], 'annotation version mismatch')
    for link in data['claim_evidence_links']:
        require(link['annotation_version'] == data['annotation_version'] and link['reason'].strip(), 'link annotation version or rationale invalid')
        c = citations.get(link['citation_id'])
        g = gold.get(link['gold_snapshot_id'])
        k = (link['evidence_id'], link['evidence_version'])
        require(c is not None and c['run_id'] == link['run_id'] and k == (c['evidence_id'], c['evidence_version']) and k in sources and g is not None, 'inconsistent claim/evidence edge')
        r = runs[link['run_id']]
        t = dt(r['timestamp'])
        qslot = slots[r['slot_id']]
        q = queries[(qslot['query_id'], qslot['query_version'])]
        require(g['entity_id'] == q['target_entity_id'] and link['gold_snapshot_id'] in qslot['gold_snapshot_ids'], 'gold not pinned by slot')
        require(dt(g['valid_from']) <= t and (g['valid_to'] is None or t < dt(g['valid_to'])), 'gold snapshot not effective at run time')
        require(link['answer_claim_text'] in safe_file(root,r['raw_path']).read_text(encoding='utf-8'), 'answer claim is not an exact raw text span')
        require(sources[k]['raw_path'] is not None or link['relation_label']=='unknown', 'unavailable source must have unknown support in this public profile')
    require(manifested == CORE | raw, 'manifest inventory differs from declared payload')
    counts = Counter(r['run_status'] for r in runs.values())
    labels = Counter(a['mention'] for a in ann.values())
    n = len(slots); attempted = n-counts['not_run']; known=labels['yes']+labels['no']
    return {'study_id':data['study_id'],'data_version':data['data_version'],'analysis_version':data['analysis_version'],
            'evidence_kind':data['evidence_kind'],'planned':n,'attempted':attempted,
            'status_counts':{k:counts[k] for k in STATUSES},'mention_labels':{k:labels[k] for k in ('yes','no','unknown')},
            'attempt_coverage':ratio(attempted,n),'known_label_coverage':ratio(known,counts['success']),
            'conditional_mention_rate':ratio(labels['yes'],known),
            'citation_records':len(citations),'claim_evidence_links':len(data['claim_evidence_links'])}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bundle',type=Path,default=Path(__file__).resolve().parent)
    parser.add_argument('--check-expected',action='store_true')
    parser.add_argument('--expected-plan-sha256', help='Independently retained pre-collection plan digest')
    args=parser.parse_args()
    try:
        result=validate(args.bundle, args.expected_plan_sha256)
        if args.check_expected:
            require(result == load_json(safe_file(args.bundle,'expected-summary.json')), 'recomputation differs from expected summary')
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    except (ValueError,OSError,KeyError,TypeError) as exc:
        print(f'INVALID: {exc}',file=sys.stderr);return 1
    return 0

if __name__=='__main__':
    sys.exit(main())
