#!/usr/bin/env python3
"""Conservative source hints; not a parser or visual audit."""
import argparse, json, re
from pathlib import Path

EXT={'.tsx','.jsx','.vue','.svelte','.html','.css','.scss','.swift','.kt','.dart','.ts','.js'}
SKIP={'node_modules','.git','dist','build','vendor','.next','.expo','coverage','__pycache__'}
RULES=[
 ('U04','Possible emoji in source (verify visible chrome vs content)',re.compile(r'[\U0001F300-\U0001FAFF\U0001F1E6-\U0001F1FF\u2600-\u27BF]')),
 ('U03','Potential generic/redundant copy (inspect context)',re.compile(r'歡迎回來|輕鬆管理|自訂您的個人|掌握您的營運|welcome back|easily manage|all in one place|your journey starts',re.I)),
 ('U05','Literal spacing candidate; compare with project tokens',re.compile(r'\b(?:padding(?:Top|Bottom|Left|Right|Horizontal|Vertical)?|margin(?:Top|Bottom|Left|Right|Horizontal|Vertical)?|gap|rowGap|columnGap|padding-[a-z]+|margin-[a-z]+)\s*:\s*[\d.]+(?:px|\b)')),
 ('U08','Possible decorative gradient/blur; inspect purpose',re.compile(r'linear-gradient\(|radial-gradient\(|backdrop-filter\s*:|<LinearGradient\b|\.ultraThinMaterial')),
 ('U01','Card-like component candidate; inspect visual boundary and purpose',re.compile(r'<(?:[A-Za-z]+)?Card(?:Content|Header|Footer)?\b|\bclass(?:Name)?\s*=\s*[\"\'][^\"\']*\bcard\b',re.I)),
]
def scan(root):
    root=Path(root)
    paths=[root] if root.is_file() else sorted(root.rglob('*'))
    results=[]
    for p in paths:
        if not p.is_file() or p.suffix.lower() not in EXT or any(x in SKIP for x in p.parts): continue
        try:
            if p.stat().st_size>1_000_000: continue
            lines=p.read_text(encoding='utf-8').splitlines()
        except (OSError,UnicodeError): continue
        for n,line in enumerate(lines,1):
            for rule,msg,rx in RULES:
                if rx.search(line):
                    results.append(dict(rule=rule,file=str(p.relative_to(root) if root.is_dir() else p.name),line=n,hint=msg,snippet=line.strip()[:180]))
    return results

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path',type=Path); parser.add_argument('--json',action='store_true')
    args=parser.parse_args()
    if not args.path.exists(): parser.error('path does not exist')
    hits=scan(args.path)
    if args.json: print(json.dumps(hits,ensure_ascii=False,indent=2))
    else:
        for h in hits: print(f"{h['file']}:{h['line']} [{h['rule']}] {h['hint']} — {h['snippet']}")
        print(f'{len(hits)} candidate hints; manual context and rendered review required.')
if __name__=='__main__': main()
