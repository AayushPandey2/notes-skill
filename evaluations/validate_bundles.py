#!/usr/bin/env python3
"""Inspect saved evaluation bundles; never infer educational quality from syntax."""
import argparse
import json
import re
from pathlib import Path
import yaml


def inspect(condition, complete_only=False):
    files=sorted(p for p in condition.rglob('*.md') if not complete_only or (p.parent/'evaluation-plan.json').exists())
    findings=[]
    def defect(p,rule,line,message):
        findings.append({'file':str(p.relative_to(condition)),'rule':rule,'line':line,'message':message})
    stats=[]
    for p in files:
        text=p.read_bytes().decode('utf-8'); lines=text.splitlines(); data={}
        for offset,char in enumerate(text):
            if ord(char)<32 and char not in '\n\t':
                defect(p,'control-character',text.count('\n',0,offset)+1,f'Raw U+{ord(char):04X}; inspect serialization before rendering')
        if not text.startswith('---\n'):
            defect(p,'frontmatter',1,'Missing line-one YAML')
        else:
            try:
                data=yaml.safe_load(text.split('---',2)[1])
                if not isinstance(data,dict): raise ValueError('frontmatter is not a mapping')
            except Exception as e: defect(p,'frontmatter',1,str(e))
        h1=[i for i,l in enumerate(lines,1) if l.startswith('# ')]
        if len(h1)!=1: defect(p,'h1',1,f'Found {len(h1)} H1s')
        fence=None; math_open=False; questions=0; answers=0
        for n,line in enumerate(lines,1):
            stripped=re.sub(r'^(?:> ?)+','',line).strip()
            m=re.match(r'^(`{3,}|~{3,})(.*)$',stripped)
            if m:
                if fence is None: fence=m[1]
                elif m[1][0]==fence[0] and len(m[1])>=len(fence): fence=None
                continue
            if fence: continue
            if stripped=='$$': math_open=not math_open
            elif '$$' in stripped and stripped.count('$$')%2:
                defect(p,'display-math',n,'Display delimiter not on separate line')
            if re.search(r'\[!success\]-',line): answers+=1
            if re.match(r'^(?:\*\*)?Q\d+[.:]',stripped): questions+=1
            if re.search(r'<svg\b|data:image/svg|!\[[^]]*\]\([^)]*\.svg(?:[?#)]|$)|!\[\[[^]]*\.svg',line,re.I):
                defect(p,'visual-allowlist',n,'Prohibited SVG embed/markup')
            link_line=re.sub(r'(`+).*?\1','',line)
            image_targets=[m[1].split('|')[0] for m in re.finditer(r'!\[\[([^]]+)\]\]',link_line)]
            image_targets += [m[1] for m in re.finditer(r'!\[[^]]*\]\(([^)]+)\)',link_line)]
            for target in image_targets:
                if re.match(r'https?://',target): continue
                target=target.split('#')[0]
                image=p.parent/target
                if not image.exists():
                    matches=list(condition.rglob(Path(target).name))
                    image=matches[0] if len(matches)==1 else image
                if not image.exists():
                    defect(p,'asset',n,f'Missing asset {target}')
                elif image.suffix.lower() in ['.png','.jpg','.jpeg','.webp']:
                    raw=image.read_bytes()
                    valid=raw.startswith(b'\x89PNG\r\n\x1a\n') or raw.startswith(b'\xff\xd8\xff') or (raw[:4]==b'RIFF' and raw[8:12]==b'WEBP')
                    if not valid: defect(p,'asset',n,f'Invalid raster signature {target}')
            for match in re.finditer(r'(?<!!)\[\[([^]]+)\]\]',link_line):
                target=match[1].split('|')[0].split('#')[0]
                if not target: continue
                candidate=target if target.endswith('.md') else target+'.md'
                local=p.parent/candidate
                matches=[f for f in files if f.name==Path(candidate).name]
                if not local.exists() and len(matches)!=1:
                    defect(p,'wikilink',n,f'Unresolved/ambiguous target {target}')
        if fence: defect(p,'code-fence',len(lines),'Unclosed code fence')
        if math_open: defect(p,'display-math',len(lines),'Unclosed display math')
        if '\ufffd' in text: defect(p,'utf8',1,'Replacement character')
        stats.append({'file':str(p.relative_to(condition)),'words':len(text.split()),'questions_detected':questions,'collapsed_answers':answers,'frontmatter':data})
    return {'condition':condition.name,'files':len(files),'findings':findings,'artifacts':stats,'educational_quality':'not inferred; requires independent artifact review'}

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('condition',type=Path); parser.add_argument('--output',type=Path); parser.add_argument('--complete-only',action='store_true'); args=parser.parse_args()
    result=inspect(args.condition,args.complete_only)
    if not result['files']: raise SystemExit('No educational artifacts found')
    serialized=json.dumps(result,indent=2,ensure_ascii=False)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True); args.output.write_text(serialized)
    print(json.dumps({k:result[k] for k in ['condition','files','findings','educational_quality']},indent=2))
    raise SystemExit(bool(result['findings']))
