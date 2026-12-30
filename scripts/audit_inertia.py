#!/usr/bin/env python3
"""Detect fixed V1 defaults and age-ambiguous erotic descriptors in active V2.3 control layers."""
from pathlib import Path
import re, sys
ROOT=Path(__file__).resolve().parents[1]
SCAN_DIRS=[ROOT/'templates', ROOT/'references/style-recipes']
SCAN_FILES=[ROOT/'SKILL.md',ROOT/'references/strategy-rules.md',ROOT/'references/request-schema.md',ROOT/'references/workflow-modes.md']
PATTERNS={
 'legacy-fixed-subject':r'East Asian woman in her mid-20s',
 'legacy-fixed-lens':r'85mm f/1\.4',
 'legacy-fixed-light':r'warm bedside light|warm candle light',
 'legacy-ranked-pose':r'all-fours.*(?:highest|preferred|max)',
 'fake-resolution':r'ultra high quality 8K|8K image',
 'age-ambiguous-baby-face':r'\bbaby[- ]?face\b',
 'age-ambiguous-fresh-youthful':r'\bfresh youthful\b',
 'age-ambiguous-doll-like':r'\bdoll[- ]?like\b',
}
files=list(SCAN_FILES)
for d in SCAN_DIRS:
    if d.exists(): files += list(d.rglob('*.md'))
hits=[]
for path in files:
    text=path.read_text(encoding='utf-8',errors='replace')
    for name,pat in PATTERNS.items():
        for m in re.finditer(pat,text,flags=re.I|re.S):
            line=text.count('\n',0,m.start())+1
            hits.append((path.relative_to(ROOT),line,name,m.group(0)[:100].replace('\n',' ')))
if hits:
    print('Anti-default-inertia audit FAILED:')
    for x in hits: print('-',*x)
    raise SystemExit(1)
print(f'Anti-default-inertia audit PASS ({len(files)} control/template files scanned).')
