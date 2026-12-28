"""Linkurile de la sfârșitul paginilor: secțiunea anterioară și cea următoare, în ordinea meniului.

Ordinea și denumirile se scriu numai aici. genereaza_site.py le pune în paginile scrise de mână, iar genereaza_actori.py, în pagina actorilor. Testul le compară cu meniul și cu titlurile paginilor.
"""
import re
PAGINI=(('index.html','Acasă','Sinteza studiului și cele zece ipoteze'),
 ('metodologie.html','Metodologie','Capitolele 2–6: literatura, corpusul, procedeele și codificarea'),
 ('ghid.html','Ghid pentru istorici, juriști și jurnaliști','Capitolul 19: un caz urmat de la întrebare la publicare'),
 ('pilon1.html','Violența după 22 decembrie','Capitolele 8–10: Ipotezele I–III'),
 ('bucuresti.html','București','Capitolul 11: studiu de caz pentru Ipotezele II și III'),
 ('pilon2.html','Documentele oficiale, verificate prin calcul','Capitolele 12–15: Ipotezele IV–VII'),
 ('pilon3.html','Explicațiile concurente și limitele calculului','Capitolele 16–18: Ipotezele VIII–X'),
 ('concluzii.html','Întrebarea, literatura și concluziile','Capitolele 1, 7 și 20'),
 ('actori.html','Actorii și relațiile dintre ei','Arborele actorilor, cu biografii și surse'),
 ('anexe.html','Anexele: reguli, dosar, surse și erată','Anexele A–E'))
def pager(f):
    i=[p[0] for p in PAGINI].index(f); L=[]
    link=lambda p,cl,et:f'    <a class="pager-link {cl}" href="{p[0]}">\n      <span class="pager-dir">{et}</span>\n      <span class="pager-title">{p[1]}</span>\n      <span class="pager-sub">{p[2]}</span>\n    </a>\n'
    if i: L.append(link(PAGINI[i-1],'prev','&#8592; Secțiunea anterioară'))
    L.append(link(PAGINI[i+1],'next','Secțiunea următoare &#8594;') if i+1<len(PAGINI) else link(PAGINI[0],'next','Înapoi la prima pagină &#8594;'))
    return f'<nav class="pager-band" aria-label="Navigare între capitole">\n  <div class="pager-grid">\n{"".join(L)}  </div>\n</nav>'
def aplica(f,t):
    t,n=re.subn(r'(?s)<nav class="pager-band".*?</nav>',lambda _:pager(f),t)
    if n!=1: raise ValueError(f'{f}: linkurile de la sfârșit apar de {n} ori')
    return t
