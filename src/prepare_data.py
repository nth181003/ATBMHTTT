"""Generate non-sensitive synthetic scenario data and a SHA256 manifest."""
import csv
import hashlib
import json
import pathlib
from dataclasses import asdict
from datetime import datetime, timezone
from model import scenarios

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / 'data'
OUT.mkdir(exist_ok=True)
rows = [asdict(s) for s in scenarios()]
assert len({s['name'] for s in rows}) == len(rows), 'Duplicate scenario ID'
path = OUT / 'scenarios.csv'
with path.open('w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
manifest = {
    'dataset': 'synthetic scenarios generated for this classroom project',
    'external_dataset_required': False,
    'source': 'src/model.py:scenarios()',
    'license': 'author-created synthetic parameters; no personal data',
    'generated_utc': datetime.now(timezone.utc).isoformat(),
    'file': str(path.relative_to(ROOT)),
    'rows': len(rows),
    'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
    'deduplication': 'scenario name must be unique',
    'train_test_leakage': 'separate RNG seeds for policy selection and evaluation; no supervised dataset',
}
(OUT / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
print('Created', path, 'and manifest.json')
