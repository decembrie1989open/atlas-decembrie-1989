#!/usr/bin/env python3
"""Caută numele persoanelor protejate în tot ce ar deveni public. Lista rămâne locală; mesajele nu redau numele.
  python3 -B teste/nume_protejate.py --commituri <argumente git rev-list>   verifică fiecare commit trimis, inclusiv textele șterse între timp
  python3 -B teste/nume_protejate.py --referinta <nume> <obiect>            numele ramurii sau al etichetei și mesajul etichetei"""
import csv,hashlib,html,re,zlib,subprocess,sys,unicodedata
from pathlib import Path
R=Path(__file__).resolve().parent.parent
BINAR={'.png':b'\x89PNG','.jpg':b'\xff\xd8\xff','.jpeg':b'\xff\xd8\xff','.webp':b'RIFF','.ico':b'\0\0\1\0','.woff':b'wOFF','.woff2':b'wOF2'}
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
def toate_codarile(b): return ' \n '.join([b.decode('utf8','replace'),b.decode('latin-1'),b.decode('iso8859-2','replace'),*(b[k:].decode(c,'replace') for c in('utf-16-le','utf-16-be') for k in(0,1))])
def text(nume,octeti):
    brut=toate_codarile(octeti)   # metadatele imaginilor și ale PDF-urilor
    if octeti[:4]==b'\x89PNG':
        i=8
        while i+8<=len(octeti):
            n=int.from_bytes(octeti[i:i+4],'big'); t=octeti[i+4:i+8]; d=octeti[i+8:i+8+n]; i+=12+n
            if t in(b'zTXt',b'iTXt',b'eXIf',b'tEXt'):
                brut+=' \n '+toate_codarile(d)
                for k in [m.start() for m in re.finditer(rb'\x78[\x01\x5e\x9c\xda]',d)]:
                    try: brut+=' \n '+toate_codarile(zlib.decompressobj().decompress(d[k:],1<<20))
                    except zlib.error: pass
    x=Path(nume).suffix.lower()
    if octeti[:5]==b'%PDF-' or x=='.pdf':
        for p in(['pdftotext','-','-'],['pdfinfo','-'],['pdfinfo','-meta','-']):
            r=subprocess.run(p,input=octeti,capture_output=True)
            if r.returncode: raise ValueError('PDF care nu poate fi citit')
            brut+=' \n '+r.stdout.decode('utf8','replace')
        return brut
    if x in BINAR:
        if not octeti.startswith(BINAR[x]): raise ValueError('conținutul nu corespunde extensiei')
        return brut
    return octeti.decode('utf8')
def admise(): return {r['fisier']:r['sha256'] for r in csv.DictReader(open(R/'teste/texte_cu_nume.csv',encoding='utf8'))}
def verifica(c,nume,octeti,A,unde=''):
    # excepția este legată de conținutul exact: orice modificare a unui document declarat îl aduce din nou la verificare
    if A.get(nume)==hashlib.sha256(octeti).hexdigest(): return []
    try: g=c(nume+' \n '+text(nume,octeti))
    except (ValueError,OSError) as x: return [f'{unde}{hash_scurt(nume) if c(nume) else nume}: nu poate fi verificat ({x if type(x) is ValueError else type(x).__name__})']
    n=f'fișierul cu codul {hash_scurt(nume)}' if c(nume) else nume
    return [f'{unde}{n}: un nume din lista protejată (rândul {i})' for i in g]
def hash_scurt(x): return hashlib.sha256(x.encode()).hexdigest()[:8]
def director(c):
    # documentele oficiale deja publicate conțin nume; ele sunt declarate prin suma de control
    A=admise(); F=[(str(f.relative_to(R)),f) for f in sorted(R.rglob('*')) if f.is_file()]
    return [x for q,f in F if q.split('/')[0] not in('.git','texte_externe') and '__pycache__' not in q for x in verifica(c,q,f.read_bytes(),A)]
def git(*a): return subprocess.run(['git',*a],capture_output=True,check=True).stdout
def commituri(c,arg):
    e=[]; A=admise(); vazut=set()
    for h in git('rev-list',*arg).decode().split():
        u=f'commitul {h[:8]}: '; e+=[f'{u}un nume din lista protejată în mesaj sau la autor (rândul {i})' for i in c(toate_codarile(git('cat-file','commit',h))+' \n '+git('show','-s','--encoding=UTF-8','--format=%an%n%ae%n%cn%n%ce%n%B',h).decode('utf8','replace'))]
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
        o=git('cat-file','tag',obj); e+=[f'eticheta {obj[:8]}: un nume din lista protejată (rândul {i})' for i in c(toate_codarile(o))]; obj=o.split(b'\n',1)[0].split()[1].decode()
    return e
if __name__=='__main__':
    n=lista()
    if n is None: sys.exit('Lipsește lista locală a numelor protejate (handoff-v3.3/nume-protejate.txt); verificarea nu se poate face.')
    a=sys.argv[1:]; c=Cautare(n); e=commituri(c,a[1:]) if a[:1]==['--commituri'] else referinta(c,*a[1:3]) if a[:1]==['--referinta'] else director(c); print('\n'.join(e[:20])); sys.exit(bool(e))
