#!/usr/bin/env python3
"""Caută numele persoanelor protejate în tot ce ar deveni public. Lista rămâne locală; mesajele nu redau numele.
  python3 -B teste/nume_protejate.py --commituri <argumente git rev-list>   verifică fiecare commit trimis, inclusiv textele șterse între timp
  python3 -B teste/nume_protejate.py --referinta <nume> <obiect>            numele ramurii sau al etichetei și mesajul etichetei"""
import csv,hashlib,html,re,subprocess,sys,unicodedata
from pathlib import Path
R=Path(__file__).resolve().parent.parent
BINAR={'.png','.jpg','.jpeg','.webp','.ico','.woff','.woff2'}   # fără text de verificat; se verifică numai numele fișierului
def lista():
    p=R.parent/'handoff-v3.3/nume-protejate.txt'
    return [l for l in p.read_text(encoding='utf8').split('\n') if l.strip()] if p.exists() else None
def cuvinte(x):
    x=''.join(c for c in unicodedata.normalize('NFKD',html.unescape(x).casefold()) if not unicodedata.combining(c)); return re.sub(r'[\W\d_]+',' ',x).split()
class Cautare:
    def __init__(s,nume):
        s.d={}
        for i,x in enumerate(sorted(nume),1):
            c=tuple(cuvinte(x)); s.d.setdefault(c[0],[]).append((c,i))
    def __call__(s,text):
        # și textul brut (atribute, comentarii), și cel fără marcaje (nume despărțite de etichete)
        return sorted({i for t in {text,re.sub(r'<[^>]*>',' ',text)} for w in [cuvinte(t)] for k,a in enumerate(w) for c,i in s.d.get(a,()) if tuple(w[k:k+len(c)])==c})
def text(nume,octeti):
    x=Path(nume).suffix.lower()
    if x in BINAR: return ''
    if x=='.pdf':
        r=subprocess.run(['pdftotext','-','-'],input=octeti,capture_output=True)
        if r.returncode: raise ValueError('PDF care nu poate fi citit')
        return r.stdout.decode('utf8')
    return octeti.decode('utf8')
def admise(): return {r['fisier']:int(r['nume_admise']) for r in csv.DictReader(open(R/'teste/texte_cu_nume.csv',encoding='utf8'))}
def verifica(c,nume,octeti,A,unde=''):
    try: g=c(nume+' \n '+text(nume,octeti))
    except (ValueError,OSError) as x: return [f'{unde}{nume}: nu poate fi verificat ({type(x).__name__})']
    return [] if len(g)==A.get(nume,0) else [f'{unde}un nume din lista protejată (rândul {i}), în fișierul nr. {hash_scurt(nume)}' if c(nume) else f'{unde}{nume}: un nume din lista protejată (rândul {i})' for i in g] or [f'{unde}{nume}: {A[nume]} nume declarate, niciunul găsit']
def hash_scurt(x): return hashlib.sha256(x.encode()).hexdigest()[:8]
def director(c):
    # documentele oficiale deja publicate conțin nume; numărul lor este declarat, iar orice nume în plus este semnalat
    A=admise(); F=[(str(f.relative_to(R)),f) for f in sorted(R.rglob('*')) if f.is_file()]
    return [x for q,f in F if q.split('/')[0] not in('.git','texte_externe') and '__pycache__' not in q for x in verifica(c,q,f.read_bytes(),A)]
def git(*a): return subprocess.run(['git',*a],capture_output=True,check=True).stdout
def commituri(c,arg):
    e=[]; A=admise(); vazut=set()
    for h in git('rev-list',*arg).decode().split():
        u=f'commitul {h[:8]}: '; e+=[f'{u}un nume din lista protejată în mesaj sau la autor (rândul {i})' for i in c(git('show','-s','--format=%an%n%cn%n%B',h).decode('utf8','replace'))]
        # fiecare fișier adăugat sau modificat, întreg, așa cum era în acel commit
        P=git('diff-tree','-r','-m','--root','-z','--no-commit-id','--no-renames','--diff-filter=d',h).decode('utf8','surrogateescape').split('\0')
        for meta,q in zip(P[::2],P[1::2]):
            mod,b=meta.split()[1],meta.split()[3]
            if (b,q) in vazut or mod=='160000': continue
            vazut.add((b,q)); e+=verifica(c,q,git('cat-file','blob',b),A,u)
    return e
def referinta(c,ref,obj):
    e=[f'numele referinței conține un nume din lista protejată (rândul {i})' for i in c(ref)]
    while git('cat-file','-t',obj).strip()==b'tag':
        o=git('cat-file','tag',obj).decode('utf8','replace'); e+=[f'eticheta {obj[:8]}: un nume din lista protejată (rândul {i})' for i in c(o)]; obj=o.split('\n',1)[0].split()[1]
    return e
if __name__=='__main__':
    n=lista()
    if n is None: sys.exit('Lipsește lista locală a numelor protejate (handoff-v3.3/nume-protejate.txt); verificarea nu se poate face.')
    a=sys.argv[1:]; c=Cautare(n); e=commituri(c,a[1:]) if a[:1]==['--commituri'] else referinta(c,*a[1:3]) if a[:1]==['--referinta'] else director(c); print('\n'.join(e[:20])); sys.exit(bool(e))
