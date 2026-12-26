#!/usr/bin/env python3
"""Validate the unchanged phase-1 split; later revisions need new baselines."""
from pathlib import Path
import hashlib, json, re, sys
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
META=json.loads((ROOT/'audit/source-map.json').read_text(encoding='utf-8'))
source=(ROOT/META['source']).read_bytes()
digest=lambda b: hashlib.sha256(b).hexdigest()
def expand(data):
    return re.sub(rb'(?m)^\\input\{([^}\r\n]+)\}\r?\n',lambda m:(ROOT/m[1].decode()).read_bytes(),data)
assert digest(source)==META['source_sha256'], 'Original snapshot changed'
source_lines=source.splitlines(keepends=True)
for p in META['parts']:
    data=(ROOT/p['path']).read_bytes()
    assert digest(data)==p['sha256'], f"Baseline part has changed: {p['path']}"
    assert data==b''.join(source_lines[p['start_line']-1:p['end_line']]),p['path']
entry=(ROOT/'数学-GPT再编.tex').read_bytes()
# The active entry has its own editor hint, in addition to the one in the preamble.
entry=re.sub(rb'^% !TeX program = xelatex\r?\n', b'', entry, count=1)
rebuilt=expand(entry)
assert rebuilt==source, 'Split has diverged from original baseline'
s=rebuilt.decode()
labels=re.findall(r'\\label\{([^}]+)\}',s)
duplicates=[k for k,n in Counter(labels).items() if n>1]
missing={}
for cmd,prefix in [('ref',''),('secref','sec:'),('chapref','chap:')]:
    refs=re.findall(r'\\'+cmd+r'\{([^}]+)\}',s)
    missing[cmd]=sorted(set(r for r in refs if prefix+r not in labels))
report={'roundtrip_byte_identical':True,'source_sha256':digest(source),'source_bytes':len(source),'source_lines':len(source.splitlines()),'split_files':len(META['parts']),'numbered_chapters':len(re.findall(r'(?m)^\s*\\chapter\{',s)),'unnumbered_chapters':len(re.findall(r'(?m)^\s*\\chapter\*\{',s)),'figure_environments':s.count('\\begin{figure}'),'labels':len(labels),'duplicate_labels':duplicates,'missing_literal_refs':missing}
print(json.dumps(report,ensure_ascii=False,indent=2))
assert not duplicates and not any(missing.values()), 'Literal reference integrity failed'
