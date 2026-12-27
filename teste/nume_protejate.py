#!/usr/bin/env python3
"""Caută numele persoanelor protejate în tot ce ar deveni public. Lista rămâne locală; mesajele nu redau numele.
  python3 -B teste/nume_protejate.py --commituri <argumente git rev-list>   verifică fiecare commit trimis, inclusiv textele șterse între timp"""
import csv,html,re,subprocess,sys,unicodedata
from pathlib import Path
R=Path(__file__).resolve().parent.parent
BINAR={'.png','.jpg','.jpeg','.webp','.ico','.woff','.woff2'}   # fără text de verificat; se verifică numai numele fișierului
def lista():
    p=R.parent/'handoff-v3.3/nume-protejate.txt'
    return [l for l in p.read_text(encoding='utf8').split('\n') if l.strip()] if p.exists() else None
def cuvinte(x):
    x=html.unescape(re.sub(r'<[^>]*>',' ',x)); x=''.join(c for c in unicodedata.normalize('NFKD',x.casefold()) if not unicodedata.combining(c)); return re.sub(r'[\W\d_]+',' ',x).split()
class Cautare:
    def __init__(s,nume):
        s.d={}
        for i,x in enumerate(sorted(nume),1):
            c=tuple(cuvinte(x)); s.d.setdefault(c[0],[]).append((c,i))
    def __call__(s,text): w=cuvinte(text); return sorted({i for k,a in enumerate(w) for c,i in s.d.get(a,()) if tuple(w[k:k+len(c)])==c})
def fisier(p):
    if p.suffix.lower() in BINAR: return ''
    if p.suffix.lower()=='.pdf':
        r=subprocess.run(['pdftotext',str(p),'-'],capture_output=True,text=True)
        if r.returncode: raise ValueError('PDF care nu poate fi citit')
        return r.stdout
    return p.read_text(encoding='utf8')
def director(c):
    # documentele oficiale deja publicate conțin nume; numărul lor este declarat, iar orice nume în plus este semnalat
    e=[]; A={r['fisier']:int(r['nume_admise']) for r in csv.DictReader(open(R/'teste/texte_cu_nume.csv',encoding='utf8'))}
    for f in sorted(R.rglob('*')):
        q=str(f.relative_to(R))
        if not f.is_file() or q.split('/')[0] in('.git','texte_externe') or '__pycache__' in q: continue
        try: t=fisier(f)
        except (ValueError,OSError) as x: e.append(f'{q}: nu poate fi verificat ({type(x).__name__})'); continue
        g=c(q+' \n '+t)
        if len(g)!=A.get(q,0): e+=[f'{q}: un nume din lista protejată (rândul {i})' for i in g] or [f'{q}: {A[q]} nume declarate, niciunul găsit']
    return e
def commituri(c,arg):
    e=[]
    for h in subprocess.run(['git','rev-list',*arg],capture_output=True,text=True,check=True).stdout.split():
        o=subprocess.run(['git','show','-m','--no-color','--no-ext-diff','--text','--format=%B','--unified=0',h],capture_output=True).stdout.decode('utf8','replace')
        o='\n'.join(l[1:] if l[:1]=='+' else l for l in o.split('\n') if l[:1]!='-'); e+=[f'commitul {h[:8]}: un nume din lista protejată (rândul {i})' for i in c(o)]
    return e
if __name__=='__main__':
    n=lista()
    if n is None: sys.exit('Lipsește lista locală a numelor protejate (handoff-v3.3/nume-protejate.txt); verificarea nu se poate face.')
    e=commituri(Cautare(n),sys.argv[2:]) if sys.argv[1:2]==['--commituri'] else director(Cautare(n)); print('\n'.join(e[:20])); sys.exit(bool(e))
