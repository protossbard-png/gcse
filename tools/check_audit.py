"""Validate the Phase 1 baseline against the supplied workbook. Requires openpyxl."""
import csv
from pathlib import Path
from openpyxl import load_workbook

root = Path(__file__).resolve().parents[1]
def rows(name):
    with (root / 'map' / (name+'.csv')).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))

links = rows('audit')
spec = rows('spec')
topics = rows('topics')
book = load_workbook(root/'references/KS4_SOW.xlsx', data_only=True)
numbers = {r[0] for r in book['Mapping'].values if r[0]}
assert len(numbers) == 88
assert {r['spec'] for r in links} == {r['id'] for r in spec}
assert {r['topic'] for r in links} == {r['id'] for r in topics}
assert len({(r['spec'], r['topic']) for r in links}) == len(links)
assert len({r['section'] for r in spec}) == 26
assert {int(r['page']) for r in spec} == set(range(6,22))
assert all(all(r.values()) for r in spec)
seen = set()
unplaced = set()
inferred = {35:15,36:16,38:18,44:17}
for r in links:
    ids = set(map(int,r['mapping_number'].split(',')))
    seen.update(ids)
    if r['slide'] != '-':
        assert 1 <= int(r['slide'].rstrip('*')) <= 19
    if r['sow_row']=='-':
        unplaced.update(ids)
        continue
    observed = set()
    for n in map(int,r['sow_row'].split(',')):
        col = 2 if int(r['topic'][1:]) <= 19 else 7
        value = book['SOW'].cell(n,col).value
        observed.add(value if value else inferred.get(n))
    assert ids & observed, (r,observed)
assert seen == numbers
assert unplaced == {30,66}
print(f'PASS {len(spec)} requirements, {len(topics)} topics, {len(links)} links, {len(seen)} workbook IDs')
