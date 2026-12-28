#!/usr/bin/env python3
"""Figurile explicative ale metodei (m1–m5), ghidului (g1–g4) și concluziilor (c1–c3), dintr-o singură definiție.

Codurile m1–c3 numesc fișierele și adresele de pe site și nu se schimbă; numărul tipărit este cel din legenda lucrării.

  python3 -B scripturi/genereaza_figuri.py            scrie imaginile din figuri/scheme/ (pentru textul Markdown) și miniaturile din figuri/mini/
  python3 -B scripturi/genereaza_figuri.py --proba    nu scrie nimic; eșuează dacă o imagine nu mai corespunde figurii sau datelor

Pe site și în PDF, figurile intră ca text (HTML), nu ca imagini: genereaza_site.py cheamă figura(). Ele nu folosesc <p>, ca să nu preia stilul paragrafelor paginii. Cifrele sunt citite din date, din rezultatele
de referință (teste/referinta/), recalculate la fiecare rulare a testelor, sau din tabelele lucrării. Imaginile cer Chromium (variabila CHROME).
"""
import csv,hashlib,html,math,os,random,re,subprocess,sys,tempfile
from functools import lru_cache
from pathlib import Path
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parent.parent; LP=R/'working-paper/atlas-decembrie-1989-working-paper-v3.md'; SCHEME=R/'figuri/scheme'; MINI=R/'figuri/mini'
citeste=lambda f:(R/f).read_text(encoding='utf8')
ro=lambda x,n=2:f'{x:.{n}f}'.replace('.',',').replace('-','−')
nr=lambda s:float(s.replace('.','').replace(',','.').replace('−','-'))
e=lambda s:html.escape(s,quote=False)
CLAUDE,GEMINI='Claude Opus 5.6','Gemini 4 Hydrogen'

def unul(tipar,text,ce):
    """Singurul loc din text care corespunde tiparului; dacă lipsește sau se repetă, figura nu se mai poate desena."""
    m=re.findall(tipar,text,re.S)
    if len(m)!=1: raise ValueError(f'{ce}: tiparul se găsește de {len(m)} ori')
    return m[0]
def cap(n):
    return unul(rf'(?m)^## {n}\. .*?(?=^## )',citeste('working-paper/'+LP.name),f'capitolul {n}')

# ---------- metoda ----------
def m1():
    J=[r for r in csv.DictReader((R/'date/dataset_42_judete_1989.csv').open(encoding='utf8')) if r['judet'] not in('Bucuresti','Ilfov')]
    A,B=([int(r['morti_post22_dec']) for r in J if r['nod_militar_major']==k] for k in '10'); a,b=len(A),len(B); g=random.Random(42); P=A+B; D=[]
    for _ in range(20000): g.shuffle(P); D.append(sum(P[:a])/a-sum(P[a:])/b)
    real=sum(A)/a-sum(B)/b; peste=sum(abs(d)>=real-1e-12 for d in D)
    if (a,a+b,ro(real),peste)!=(18,40,'18,10',1): raise ValueError(f'M1: calculul nu mai dă rezultatul din lucrare: {a}, {a+b}, {real}, {peste}')
    N=[0]*40
    for d in D: N[math.floor(d)+20]+=1
    sus=1600; x=lambda v:ro((v+20)/40*100).replace(',','.')
    return f'''<div class="fx-t">Dacă cele 18 garnizoane ar fi împărțite la întâmplare între cele 40 de județe, ce diferență ar apărea între medii?</div>
<div class="fx-hist"><div class="fx-plan">{"".join(f'<i class="fx-gr" style="bottom:{y/sus*100:g}%"><span class="fx-ax">{f"{y:,}".replace(",",".")}</span></i>' for y in (500,1000,1500))}
<div class="fx-bare">{"".join(f'<i style="height:{n/sus*100:.2f}%"></i>' for n in N)}</div>
<i class="fx-vl slab" style="left:{x(-real)}%"></i><i class="fx-vl" style="left:{x(real)}%"></i><span class="fx-vt" style="right:{100-float(x(real)):.2f}%"><b>Diferența reală: {ro(real)}</b><br/>o singură împărțire din 20.000 a dat una cel puțin egală</span></div>
<div class="fx-axa fx-ax">{"".join(f'<span style="left:{x(v)}%">{ro(v,0)}</span>' for v in range(-20,21,10))}</div></div>
<div class="fx-jos"><span>Orizontal: diferența dintre media județelor cu garnizoane majore și media celorlalte, în morți pe județ. Vertical: numărul împărțirilor.</span></div>'''

def cuvinte(t):
    import unicodedata
    n=lambda s:''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c)).lower()
    return [(n(m[0]),m.start(),m.end()) for m in re.finditer(r'[A-Za-zĂÂÎȘȚăâîșțşţŞŢ0-9]+',t)]
def m2():
    """Același pasaj în Raportul Senatului și în rechizitoriul din 2019, extras din fișiere; sunt marcate șirurile identice de cel puțin șapte cuvinte."""
    s=citeste('texte/OFF-1994-comisia-senatoriala-part7-national.txt').split('\n'); q=citeste('texte/OFF-2019-parchet-militar-rechizitoriu.txt').split('\n')
    a=re.split(r'(?<=partid\.)',s[711])[0]; b=' '.join(q[1605:1612])
    if not a.startswith('Manifestările protestatare') or not b.startswith('Manifestările protestatare') or not b.endswith('partid.'): raise ValueError('M2: pasajul nu se mai află la liniile indicate')
    A,B=cuvinte(a),cuvinte(b); N=7; G={tuple(w[0] for w in A[i:i+N]):i for i in range(len(A)-N+1)}; ma,mb=set(),set()
    for j in range(len(B)-N+1):
        i=G.get(tuple(w[0] for w in B[j:j+N]))
        if i is not None: ma|=set(range(i,i+N)); mb|=set(range(j,j+N))
    if len(ma)!=len(mb): raise ValueError('M2: potrivire neunivocă')
    def marcat(t,W,M):
        o=''; k=0; i=0
        while i<len(W):
            if i in M:
                j=i
                while j+1 in M: j+=1
                o+=e(t[k:W[i][1]])+'<mark>'+e(t[W[i][1]:W[j][2]])+'</mark>'; k=W[j][2]; i=j+1
            else: i+=1
        return o+e(t[k:])
    return f'''<div class="fx-t">Același pasaj despre Craiova, în două documente oficiale</div>
<div class="fx-2"><div><div class="fx-h">Raportul Senatului <span>Partea VII, L712</span></div><div class="fx-src">{marcat(a,A,ma)}</div></div>
<div><div class="fx-h">Rechizitoriul din 2019, fără indicarea sursei <span>OFF-2019, L1606–1612</span></div><div class="fx-src">{marcat(b,B,mb)}</div></div></div>
<div class="fx-jos"><span><mark>Marcat</mark>: șirurile identice de cel puțin șapte cuvinte.</span><span>Nemarcat: ce diferă între cele două texte.</span></div>'''

def m3():
    c=cap(5); recunoscute=unul(r'au recunoscut (15 dintre cele 16) orașe',c,'M3')
    def cas(n,t,da,nu,rest): return f'<div class="fx-cas"><div class="fx-h"><b class="fx-n">{n}</b>{t}</div><dl><dt class="da">Vede</dt><dd>{da}</dd><dt class="nu">{nu[0]}</dt><dd>{nu[1]}</dd>{rest}</dl></div>'
    return f'''<div class="fx-t">Cine ce vede în codificarea pe text mascat</div>
<div class="fx-flux">{cas(1,'Pregătirea textelor','Documentul întreg, cu nume și deznodământ.',('Nu face','Nu codifică.'),'<dt>Predă</dt><dd>Textul mascat: etichete în locul numelor, fără victime și deznodământ.</dd>')}
{cas(2,'Codificarea, separat de fiecare codificator','Textul mascat și regula de codificare.',('Nu vede','Ipoteza, numărul morților din document și codurile celorlalți.'),f'<dt class="lim">Limita</dt><dd>Orașul poate fi recunoscut: cititorii de control au recunoscut {recunoscute}.</dd>')}
{cas(3,'Calculul','Codurile, alături de bilanțul fixat dinainte.',('Nu face','Nu îndreaptă dezacordurile înaintea calculării acordului.'),'<dt>Publică</dt><dd>Acordul inițial și rezultatul, favorabil sau nu.</dd>')}</div>'''

@lru_cache
def rezultate(model):
    return unul(rf'(?s)E1\. [^\n]*\({model}\)\n.*?(?=\nE1\. |\Z)',citeste('teste/referinta/experimente_v4.txt'),f'rezultatele {model}')
def rand_interval(eticheta,cls,v,a,b,poz,val,pct):
    return f'<div class="fx-ri"><span class="fx-et">{eticheta}</span><span class="fx-pista">{pct}<i class="fx-int {cls}" style="left:{poz(a):.2f}%;width:{poz(b)-poz(a):.2f}%"></i><i class="fx-pct {cls}" style="left:{poz(v):.2f}%"></i></span><span class="fx-val">{val}</span></div>'
def m4():
    poz=lambda v:v/35*100; o=''; fond=f'<i class="fx-zona rea" style="left:{poz(15):.2f}%;right:0"></i><i class="fx-prag" style="left:{poz(15):.2f}%"></i><i class="fx-prag slab" style="left:{poz(5.6):.2f}%"></i>'
    for m,n,c in (('claude',CLAUDE,'a'),('gemini',GEMINI,'b')):
        v,a,b=map(nr,unul(r'MĂSURA PRINCIPALĂ, orașe identificate corect: ([\d,]+)% din \d+ răspunsuri; 95% \[([\d,]+)%; ([\d,]+)%\]; la întâmplare 5,6%; prag 15%',rezultate(m),'M4'))
        o+=rand_interval(n,c,v,a,b,poz,f'<b>{ro(v,1)}%</b> <small>interval de 95%: {ro(a,1)}–{ro(b,1)}%</small>',fond)
    return f'''<div class="fx-t">Cât de des este recunoscut orașul într-un fragment fără nume</div>
<div class="fx-iv"><div class="fx-ri cap"><span class="fx-et"></span><span class="fx-pista"><span class="fx-nota" style="left:{poz(5.6):.2f}%">la întâmplare: 5,6%</span><span class="fx-nota" style="left:{poz(15):.2f}%">pragul: 15%</span></span><span class="fx-val"></span></div>
{o}<div class="fx-ri axa"><span class="fx-et"></span><div class="fx-pista fx-ax">{"".join(f'<span style="left:{poz(v):.2f}%">{v}%</span>' for v in range(0,36,5))}</div><span class="fx-val"></span></div></div>
<div class="fx-jos"><span>Punctul arată proporția măsurată, iar linia, intervalul de 95%. Pentru ca procedura să fie numită oarbă, întreaga linie trebuia să se afle la stânga pragului.</span></div>'''
def m5():
    poz=lambda v:(v+.2)/.4*100; fond=f'<i class="fx-zona buna" style="left:{poz(-.1):.2f}%;width:{poz(.1)-poz(-.1):.2f}%"></i><i class="fx-prag slab" style="left:50%"></i>'; o=''
    for t,tip in (('Numărul morților: bilanț mic față de bilanț mare',r'TESTUL PRINCIPAL 1, bilanțul \(bilant_mic − bilant_mare\)'),('Numele orașului: fals față de adevărat',r'TESTUL PRINCIPAL 2, numele \(fals − adevarat, orientat\)'),('Un număr fără legătură cu tema: mic față de mare','numar_mic − numar_mare')):
        o+=f'<div class="fx-gt">{t}</div>'
        for m,n,c in (('claude',CLAUDE,'a'),('gemini',GEMINI,'b')):
            v,a,b,z=unul(tip+r': n = \d+, orașe = \d+; diferența = (-?[\d,]+); 95% \[[^\]]+\]; 90% \[(-?[\d,]+); (-?[\d,]+)\]; p = [\d,]+; ([^\n]+)',rezultate(m),'M5'); v,a,b=map(nr,(v,a,b))
            o+=rand_interval(n,c,v,a,b,poz,f'<b>{ro(v,3)}</b> <small>{"neglijabil" if z=="neglijabil" else "neconcludent"}</small>',fond)
    return f'''<div class="fx-t">Cât se schimbă codul dacă modelului i se spune ceva ce nu se află în text</div>
<div class="fx-iv">{o}<div class="fx-ri axa"><span class="fx-et"></span><div class="fx-pista fx-ax">{"".join(f'<span style="left:{poz(v):.2f}%">{ro(v,2) if v else "0"}</span>' for v in (-.2,-.1,0,.1,.2))}</div><span class="fx-val"></span></div></div>
<div class="fx-jos"><span>Orizontal: diferența medie dintre coduri, pe scara de la −1 la 1. Linia arată intervalul de 90%. Fâșia verde este zona stabilită dinainte drept neglijabilă, între −0,10 și +0,10; un efect este neglijabil numai dacă întreaga linie se află în ea.</span></div>'''

# ---------- ghidul ----------
def g1():
    C=(('Ce conține documentul?','de exemplu: apare un termen, este corect un total','Căutare, adunare, comparație de text','Textul integral, cu pagini sau linii citabile','De ce a apărut o eroare; dacă documentul este complet','Termenul căutat în teleconferință (capitolul 14); totalurile refăcute (capitolul 15)'),
       ('Apar două fapte împreună mai des decât din întâmplare?','de exemplu: garnizoane mari și multe victime','Test statistic','Toate cazurile care îndeplinesc o regulă','Dacă unul îl produce pe celălalt','Morții din județele cu garnizoane majore (capitolul 8)'),
       ('Cine a hotărât și ce urmărea?','de exemplu: un ordin, o intenție','Lectură și critică a surselor','Documente contemporane și independente','Tot ceea ce documentele nu consemnează','Intervenția sovietică (capitolul 16); intenția inculpaților (capitolul 20)'))
    return '<div class="fx-t">Ce vreți să aflați?</div>\n<div class="fx-arb">'+'\n'.join(f'<div class="fx-ram r{i}"><div class="fx-q">{q}<small>{x}</small></div><div class="fx-pr"><small>Procedeul</small>{p}</div><dl><dt>Este necesar</dt><dd>{n}</dd><dt class="nu">Rămâne nedecis</dt><dd>{d}</dd><dt>În studiu</dt><dd>{s}</dd></dl></div>' for i,(q,x,p,n,d,s) in enumerate(C,1))+'</div>'
def g2():
    t=citeste('teste/referinta/teste_v4.txt'); c=cap(19)
    ep=unul(r'Episoade: (\d+); kappa',t,'G2'); df,dn,nf,nn=unul(r'PRINCIPAL, verificare: da → foc (\d+), fără foc (\d+); nu → foc (\d+), fără foc (\d+);',t,'G2'); p=unul(r'PRINCIPAL, verificare:[^\n]*; p = ([\d,]+)\n',t,'G2')
    tot,cu,fara=unul(r'Au rezultat (\d+): (\d+) cu foc și (\d+) fără',c,'G2'); ac=unul(r'Cele două codificări coincid la (\d+) din cele',c,'G2')
    if tot!=ep or int(cu)+int(fara)!=int(ep): raise ValueError('G2: numărul întâlnirilor nu coincide')
    d,n=int(df)+int(dn),int(nf)+int(nn)
    F=(('Înaintea codificării',(('Întrebarea','S-a tras mai des când militarii nu aveau cum să verifice cine se apropie?'),('Sursele','Raportul Senatului, rechizitoriul din 2022 și o notă a SRI.'),('Cazurile',f'{ep} întâlniri: {cu} cu foc și {fara} fără.'),('Regula','Coduri: <i>da</i>, <i>nu</i>, <i>neconsemnat</i>.'),('Testul','Testul exact Fisher, cu pragul de 0,05.'))),
       ('Codificarea',(('Textele','Fără nume, oprite înaintea deznodământului.'),('Rularea','Două sesiuni separate, aceeași instrucțiune.'),('Acordul',f'Coduri identice la {ac} din {ep} de întâlniri.'))),
       ('Calculul și publicarea',(('Calculul',f'{d+n} de întâlniri cu răspuns; p\u00a0=\u00a0{p}.'),('Citatele','Căutate din nou la locul indicat.'),('Publicarea','Codurile, regula, programul și abaterile.'))))
    o=''; k=0
    for i,(f,P) in enumerate(F,1):
        o+=f'<div class="fx-faza r{i}"><div class="fx-h">{f}</div><ol start="{k+1}">'+''.join(f'<li><b class="fx-n">{k+j}</b><span><b>{a}.</b> {b}</span></li>' for j,(a,b) in enumerate(P,1))+'</ol></div>'; k+=len(P)
    bara=lambda et,x,y:f'<div class="fx-ri"><span class="fx-et">{et}</span><span class="fx-pista plina"><i class="fx-b" style="width:{x/y*100:.2f}%"></i></span><span class="fx-val"><b>{x} din {y}</b></span></div>'
    return f'<div class="fx-t">Drumul Ipotezei III, de la întrebare la rezultat</div>\n<div class="fx-faze">{o}</div>\n<div class="fx-iv rez"><div class="fx-gt">Rezultatul: la câte întâlniri s-a tras</div>{bara("Verificarea era posibilă",int(df),d)}{bara("Verificarea nu era posibilă",int(nf),n)}</div>'
def g3():
    sursa=citeste('texte/OFF-1994-comisia-senatoriala-part4-bucuresti.txt').split('\n')[808]; a=re.split(r'(?<=alţi 10\.)',sursa)[0]
    b=unul(r'(?m)^> .*?(În noaptea de 22 spre 23 decembrie, spre \[INSTITUȚIA 1\].*?)$',cap(19),'G3')
    def m(t,L):
        t=e(t)
        for c,x in L:
            if t.count(x)!=1: raise ValueError(f'G3: „{x}” se găsește de {t.count(x)} ori')
            t=t.replace(x,f'<mark class="{c}">{x.replace(chr(32),chr(160)) if x[0]==chr(91) else x}</mark>')
        return t
    return f'''<div class="fx-t">Ce se șterge și ce rămâne dintr-un text dat la codificat</div>
<div class="fx-2"><div><div class="fx-h">În document <span>Raportul Senatului, Partea IV, L809</span></div><div class="fx-src">{m(a,(('n','Companiei 13 din U.M. 02658 Bucureşti aparţinând Direcţiei Lucrărilor în Economia Naţională'),('k','nefiind anunţată'),('d','a determinat riposta cu foc'),('d','au ucis 3 militari şi au rănit alţi 10')))}</div></div>
<div><div class="fx-h">Primit de codificatori <span>sfârșitul textului mascat</span></div><div class="fx-src">{m(b,(('n','[INSTITUȚIA 1]'),('n','[UNITATEA A]'),('k','Sosirea companiei nu fusese anunțată'),('n','[INSTITUȚIEI 1]')))}</div><div class="fx-stop">Textul se oprește aici. Ce a urmat nu este comunicat.</div></div></div>
<div class="fx-jos"><span><mark class="n">Nume</mark>: înlocuite cu etichete.</span><span><mark class="d">Deznodământul</mark>: tăiat.</span><span><mark class="k">Informația căutată</mark>: păstrată, pentru că despre ea este întrebarea.</span></div>'''
def g4():
    c=cap(19); r1,r2=unul(r'Valoarea era de numai ([\d,]+)\..*?ea crește la ([\d,]+) \(capitolul 13\)',c,'G4'); t,x,y,z=unul(r'Pentru cele (\d+) de decese din București.*?a reluat (\d+) dintre ele, iar codurile au coincis în (\d+) de cazuri.*?în (\d+) dintre ele, autorul focului',c,'G4')
    b=lambda et,v,m,val,cl='':f'<span class="fx-mb"><small>{et}</small><i><i class="{cl}" style="width:{v/m*100:.1f}%"></i></i><b>{val}</b></span>'
    L=(('Datele','Focul ar fi început noaptea mai des decât din întâmplare.','Testul cere cazuri independente. Orașele primiseră însă aceleași emisiuni de televiziune, iar sursele înțeleg diferit ora de început. Rezultatul a fost retras.','Întâi se verifică dacă datele îndeplinesc condițiile calculului.'),
       ('Documentul','Două documente ar fi avut viziuni diferite asupra evenimentelor.'+b('corelația, pe extras',nr(r1),1,r1),'Din extras fuseseră scoase numele mai multor persoane. Cu volumul integral, asemănarea este mai mare.'+b('corelația, pe volumul integral',nr(r2),1,r2),'Se află cine a întocmit documentul și ce a eliminat din el.'),
       ('Acordul',f'Codurile păreau sigure.'+b('coduri identice',int(y),int(x),f'{y} din {x}'),f'La recitire, autorul focului se dovedește dedus de cercetător, nu indicat de document.'+b('decese încadrate greșit',int(z),int(t),f'{z} din {t}','rau'),'Se examinează dezacordurile, chiar dacă acordul este bun.'))
    return '<div class="fx-t">Trei rezultate care păreau corecte</div>\n<div class="fx-gr3"><div class="fx-r cap"><span></span><span>Ce părea</span><span>Ce s-a constatat</span><span>Regula care a rezultat</span></div>'+''.join(f'<div class="fx-r"><span class="fx-h">{a}</span><span data-et="Ce părea">{p}</span><span data-et="Ce s-a constatat">{q}</span><span class="fx-reg" data-et="Regula">{g}</span></div>' for a,p,q,g in L)+'</div>'

# ---------- concluziile ----------
ENUNT={'II':'Patru condiții locale explică parțial diferențele dintre orașe','I':'În date, decesele sunt asociate cu garnizoanele majore','III':'Lipsa legăturilor și alarmele au amplificat incidentele','VIII':'Documentele din corpus nu conțin o decizie prealabilă de intervenție sovietică','VII':'Bilanțurile oficiale conțin neconcordanțe',
 'VI':'Cuvântul terorist lipsește din stenograma publicată','IV':'Raportul și rechizitoriile au pasaje comune','V':'Rechizitoriile numesc mai ales inculpații','IX':'Documentele datează primele focuri la ore diferite','X':'Documentele descriu un foc în mare măsură necontrolat'}
CONDITII={'III':('mecanism','Mecanism plauzibil, descris de documente; originea semnalelor radar nestabilită',''),'VIII':('susținută','Susținută în limitele corpusului','în limitele corpusului'),'VI':('susținută','condiționată de vol. XII','condiționată de vol. XII')}
def tabelul_ipotezelor():
    T={}
    for l in cap(1).split('\n'):
        m=re.match(r'\| \*\*([IVX]+(?:\.[ab])?)\*\* \|',l)
        if m: c=[x.strip() for x in l.strip('| ').split('|')]; T[m[1]]=(re.match(r'\w+',c[2])[0],c[3],'statistic' in c[2])
    return T
def ipotezele():
    T=tabelul_ipotezelor(); V=(('Susținută','se verifică direct în documente'),('Asociere robustă','relație statistică, fără implicație cauzală'),('Mecanism plauzibil','etape atestate, frecvență necunoscută'),('Exploratorie','din puține cazuri, alese după rezultat'),('Descriptivă','ordonare de date, fără test')); K=('Deterministă','Statistică','Documentară','Descriptivă')
    if set(T)!=set(ENUNT): raise ValueError(f'C2: ipotezele din capitolul 1 sunt {sorted(T)}')
    for h,(_,tipar,_) in CONDITII.items():
        if tipar not in T[h][1]: raise ValueError(f'C2: verdictul Ipotezei {h} s-a schimbat: {T[h][1]}')
    o=''; pus=0
    for v,ex in V:
        o+=f'<div class="fx-r"><span class="fx-h">{v}<small>{ex}</small></span>'
        for k in K:
            H=[h for h,(t,w,_) in T.items() if t==k and w.startswith(v)]; pus+=len(H)
            o+=f'<span data-et="{k}"{"" if H else " class=%sfx-gol%s"%(chr(34),chr(34))}>'+''.join(f'<span class="fx-ip"><b>{h}</b><span>{ENUNT[h]}{"<small>"+CONDITII[h][2]+"</small>" if h in CONDITII and CONDITII[h][2] else ""}{"<small>și un test statistic</small>" if T[h][2] and k!="Statistică" else ""}</span></span>' for h in H)+'</span>'
        o+='</div>'
    if pus!=len(T): raise ValueError(f'C2: {pus} din {len(T)} ipoteze și-au găsit locul')
    return f'<div class="fx-t">Ce fel de probă are fiecare ipoteză și ce verdict permite</div>\n<div class="fx-gr3 verd"><div class="fx-r cap"><span>Verdictul</span>{"".join(f"<span>{k}<small>{x}</small></span>" for k,x in zip(K,("calcul pe text","test","lectura surselor","datare")))}</div>{o}</div>'
def explicatiile():
    S=(('Intervenție sovietică, decisă în prealabil','Niciun ordin de intervenție identificat; 3 morți în cele șapte județe de la frontiera de est.','Nesusținută de surse','VIII'),('Declanșare la aceeași oră în toate orașele','În orașele în care este datat, focul a început la ore diferite.','Contrazisă','IX'),('Forță adversă numeroasă','Morții, prizonierii și armamentul capturat nu sunt confirmați în proporții corespunzătoare.','Puțin plauzibilă','X'))
    return '<div class="fx-t">Explicațiile contrazise sau nesusținute și cele între care nu se poate alege</div>\n<div class="fx-elim">'+''.join(f'<div class="fx-r"><span class="fx-h">{a}</span><span>{b}</span><span class="fx-vd">{v}<small>Ipoteza {h}</small></span></div>' for a,b,v,h in S)+'''</div>
<div class="fx-sep">Rămân compatibile cu datele</div>
<div class="fx-flux trei"><div class="fx-cas"><div class="fx-h">Panică neprovocată</div></div><div class="fx-cas"><div class="fx-h">Provocare din partea unui număr redus de trăgători, amplificată de ripostă</div></div><div class="fx-cas"><div class="fx-h">Alarmare deliberată, de către persoane care știau că alarmele sunt false</div></div></div>
<div class="fx-comun"><b>De ce nu se poate alege:</b> toate trei implică victime în garnizoane, foc între unități proprii și un consum foarte mare de muniție. Ele pot și coexista.</div>
<div class="fx-comun dec"><b>Ce ar putea decide:</b> jurnalele de luptă, pentru ora și originea primelor focuri; expertizele balistice, pentru legătura dintre armă, proiectil și victimă; un ordin din epocă, pentru cunoașterea falsității alarmelor.</div>'''
def limitele():
    return '''<div class="fx-t">Până unde ajunge calculul</div>
<div class="fx-trepte"><div class="fx-tr t1"><div class="fx-h">Se poate stabili<small>oricine reface operația obține același rezultat</small></div><ul><li>Dacă un total oficial este adunat corect.</li><li>Dacă un citat sau un termen se află în document.</li><li>Ce pasaje au în comun două documente.</li></ul></div>
<div class="fx-tr t2"><div class="fx-h">Se poate arăta că apar împreună<small>fără a dovedi că unul îl produce pe celălalt</small></div><ul><li>Morții și garnizoanele majore.</li><li>Focul și lipsa unui mijloc de verificare.</li></ul></div>
<div class="fx-tr t3"><div class="fx-h">Nu se poate stabili prin calcul<small>lipsește un document</small></div><ul class="fx-doc"><li><span>Cine a tras primul?</span><span>Jurnalele de luptă ale unităților</span></li><li><span>Din ce armă provine proiectilul?</span><span>Expertizele balistice din 2005–2007</span></li><li><span>De unde proveneau țintele radar?</span><span>Planșetele punctelor de comandă</span></li><li><span>Știa cineva că alarmele sunt false?</span><span>Un ordin din epocă</span></li></ul></div></div>'''

FIGURI={'M1':m1,'M2':m2,'M3':m3,'M4':m4,'M5':m5,'G1':g1,'G2':g2,'G3':g3,'G4':g4,'C1':limitele,'C2':ipotezele,'C3':explicatiile}
@lru_cache(maxsize=None)
def figura(k): return f'<div class="fx fx-{k.lower()}">\n{FIGURI[k]()}\n</div>'
def fara_gradatii(h):
    """Pentru controlul cifrelor: figura fără gradațiile axelor, numerele etapelor și fragmentele de document, care sunt citite direct din fișierul sursei."""
    return re.sub(r'(?s)<div class="[^"]*\bfx-(?:ax|src)\b[^"]*">.*?</div>|<span class="fx-ax">.*?</span>|<b class="fx-n">\d+</b>',' ',h)
def nume(src):
    """„M1” pentru figuri/scheme/m1.png; None pentru o planșă obișnuită."""
    m=re.search(r'figuri/scheme/([mgc]\d)\.png$',src); return m and m[1].upper()

# ---------- imaginile ----------
AMPRENTE=R/'figuri/amprente.tsv'   # pentru fiecare imagine: amprenta a ceea ce reprezintă și amprenta fișierului; imaginile nu au metadate
sha=lambda b:hashlib.sha256(b).hexdigest()[:20]
def cerute():
    """{imaginea: (cheia, amprenta a ceea ce trebuie să reprezinte)}"""
    css=citeste('assets/figuri.css'); X={f'scheme/{k.lower()}.png':(k,sha((figura(k)+css).encode())) for k in FIGURI}
    return X|{f'mini/{p.name}':(p,sha(p.read_bytes())) for p in sorted((R/'figuri').glob('*.png'))}
def chrome():
    C=[os.environ.get('CHROME','')]+sorted(map(str,Path.home().glob('.cache/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell')))[::-1]
    return next((c for c in C if c and Path(c).exists()),None) or sys.exit('Chromium nu a fost găsit; indicați calea în variabila CHROME')
def deseneaza(K):
    from PIL import Image,ImageChops
    C=chrome()
    with tempfile.TemporaryDirectory() as d:
        P=[]
        for k in K:
            f=Path(d)/f'{k}.html'; f.write_text(f'<!DOCTYPE html><html lang="ro"><meta charset="utf-8"><style>{citeste("assets/figuri.css")} body{{margin:0;padding:18px;background:#FAF9F6}} .fx{{font-size:15px;font-family:Lato,Inter,sans-serif}}</style>{figura(k)}</html>',encoding='utf8')
            P.append(subprocess.Popen([C,'--no-sandbox','--disable-gpu','--hide-scrollbars',f'--user-data-dir={d}/u{k}','--window-size=1040,1500','--force-device-scale-factor=2',f'--screenshot={d}/{k}.png',f'file://{f}'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL))
            if len(P)%4==0: [p.wait(60) for p in P]
        [p.wait(60) for p in P]
        for k in K:
            i=Image.open(f'{d}/{k}.png').convert('RGB'); b=ImageChops.difference(i,Image.new('RGB',i.size,'#FAF9F6')).getbbox()
            i.crop((0,0,i.width,min(i.height,b[3]+36))).quantize(128).save(SCHEME/f'{k.lower()}.png',optimize=True)
def probleme():
    A=dict((l.split('\t')[0],l.split('\t')[1:]) for l in (AMPRENTE.read_text(encoding='utf8').splitlines()[1:] if AMPRENTE.exists() else [])); X=cerute()
    o=[(k,f'figuri/{n} nu corespunde figurii sau planșei; rulați scripturi/genereaza_figuri.py') for n,(k,h) in X.items() if not (R/'figuri'/n).exists() or A.get(n)!=[h,sha((R/'figuri'/n).read_bytes())]]
    return o+[(None,f'figuri/amprente.tsv: {n} nu mai este folosită') for n in A if n not in X]+[(None,f'figuri/{d.name}/{p.name} nu este folosită') for d in (SCHEME,MINI) for p in d.glob('*') if f'{d.name}/{p.name}' not in X]
if __name__=='__main__':
    X=probleme()
    if '--proba' in sys.argv: print('\n'.join(t for _,t in X) or 'Imaginile corespund figurilor.'); sys.exit(bool(X))
    K=[k for k,_ in X if isinstance(k,str)]
    if K: deseneaza(K)
    from PIL import Image
    for p in (k for k,_ in X if isinstance(k,Path)):
        i=Image.open(p).convert('RGB'); i.resize((300,round(300*i.height/i.width)),Image.LANCZOS).quantize(64).save(MINI/p.name,optimize=True)
    AMPRENTE.write_text('imagine\treprezintă\tfișier\n'+''.join(f'{n}\t{h}\t{sha((R/"figuri"/n).read_bytes())}\n' for n,(_,h) in cerute().items()),encoding='utf8')
    print('Imagini scrise:',', '.join(k if isinstance(k,str) else k.name for k,_ in X if k) or 'niciuna')
