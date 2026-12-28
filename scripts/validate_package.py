from pathlib import Path
import json
r=Path(__file__).resolve().parents[1]
for n in ('PRD','SAD','DMD','ARP','DAS','MKA','UXS','IMP'):
 assert (r/'docs/specifications'/f'{n}-001.md').is_file(), n
for n in ('product','engineering','data','ai','research'):
 assert (r/'departments'/n/'department.yaml').is_file(), n
for p in (r/'contracts/schemas').glob('*.json'):
 s=json.loads(p.read_text()); assert set(s['required']) <= set(s['properties']), p
print('PASS: 8 specifications, 5 manifests, JSON schema structure. Not semantic or runtime validation.')
