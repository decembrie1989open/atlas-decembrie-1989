#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controalele procedeelor de text din capitolele 12–14, după date/protocol_controale_text.md.

  python3 scripturi/controale_text.py           refă calculele și le compară cu date/controale_text.csv
  python3 scripturi/controale_text.py --scrie   scrie date/controale_text.csv
  python3 scripturi/controale_text.py --proba   verifică funcțiile pe texte inventate

Fără texte_externe/, C1 și C2 nu se pot reface; valorile lor sunt citite din tabel."""
import contextlib, csv, io, random, re, sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze_pillar2_pillar3 as P

R = Path(__file__).resolve().parent.parent
TABEL = R / 'date/controale_text.csv'
PRAGURI = (8, 10, 12, 15, 20, 30)
FORME = ('terorist', 'teroristi', 'teroriste', 'terorism', 'teroare')
INCULPATI, REPETARI, MARIME = 3, 20000, 12


def pasaje(a, b, n=7, gol=4, minim=12, identice=0.0, strict=False):
    """Pasajele comune: (început în A, sfârșit în A, început în B, sfârșit în B, cuvinte din A aflate în șiruri identice).
    Șirurile identice de n cuvinte sunt legate dacă între ele diferă cel mult `gol` cuvinte (strict: niciunul)."""
    poz = defaultdict(list)
    for j in range(len(b) - n + 1): poz[tuple(b[j:j + n])].append(j)
    lant = []; deschise = []
    for i in range(len(a) - n + 1):
        L = poz.get(tuple(a[i:i + n]), ())
        if len(L) > 15: continue                      # formulele foarte frecvente, ca în programul principal
        deschise = [c for c in deschise if i - c[-1][0] <= n + gol]
        for j in L:
            for c in reversed(deschise):
                di, dj = i - c[-1][0], j - c[-1][1]
                if (di == dj == 1) if strict else (0 < di <= n + gol and 0 < dj <= n + gol and abs(di - dj) <= 3):
                    c.append((i, j)); break
            else:
                c = [(i, j)]; deschise.append(c); lant.append(c)
    o = []
    for c in lant:
        s, e, t, u = c[0][0], c[-1][0] + n, c[0][1], c[-1][1] + n
        k = len({x + d for x, _ in c for d in range(n)})
        if min(e - s, u - t) >= minim and k >= identice * (e - s): o.append((s, e, t, u, k))
    return o


def acoperire(sp): return {i for s, e, *_ in sp for i in range(s, e)}


def distanta(a, b, prag=2):
    if abs(len(a) - len(b)) > prag: return prag + 1
    v = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        w = [i]
        for j, y in enumerate(b, 1): w.append(min(v[j] + 1, w[-1] + 1, v[j - 1] + (x != y)))
        v = w
    return v[-1]


def cautare(text):
    """Căutarea rădăcinii „teror”: în cuvinte, în textul fără spații și printre cuvintele apropiate."""
    w = P.tokenize(text)
    return {'cuvinte': len(w), 'gasite': sum(x.startswith('teror') for x in w), 'fara_spatii': ''.join(w).count('teror'),
            'apropiate': sorted({x for x in w if not x.startswith('teror') and any(distanta(x, f) <= 2 for f in FORME)})}


def liste(randuri):
    """Ponderea inculpaților, cu liste de persoane diferite. randuri: (inculpat, [senat, 2019, 2022])."""
    I = [v for k, v in randuri if k]; A = [v for k, v in randuri if not k]
    def pond(alti): return [sum(x[c] for x in I) / (sum(x[c] for x in I) + sum(x[c] for x in alti)) for c in range(3)]
    fara = [pond(A[:k] + A[k + 1:]) for k in range(len(A))]
    g = random.Random(42); ex = [pond(g.sample(A, min(MARIME, len(A)))) for _ in range(REPETARI)]
    unu = [[x[c] / sum(v[c] for _, v in randuri) for c in range(3)] for x in I]
    return pond(A), fara, ex, unu


def interval(v):
    v = sorted(v); n = len(v); return v[int(.025 * n)], v[n // 2], v[int(.975 * n) - 1]


pr = lambda x, z=1: f'{100 * x:.{z}f}'.replace('.', ',')
nr = lambda x, z=2: f'{x:.{z}f}'.replace('.', ',')


def calc_externe():
    """C1 și C2; None dacă lipsesc textele nepublicate."""
    lin = P.citeste_paginat(P.OFF2019I); tism = R / 'texte_externe/OFF-2006-comisia-tismaneanu-raport.txt'
    if lin is None or not tism.exists(): return None
    T, L, _ = P.unitati(lin)
    a = next(l for n, l in P.CAP_2019I if n.startswith('I ') or n == 'I-II'); b = next(l for n, l in P.CAP_2019I if n.startswith('VIII'))
    sus = {i for i, l in enumerate(L) if a <= l < b}; n1, n2 = len(sus), len(T) - len(sus)
    cit = lambda sab: [P.tokenize(f.read_text(encoding='utf8')) for f in sorted((R / 'texte').glob(sab))]
    G = {'Senat': cit('OFF-1994-*.txt'), 'SRI': cit('PRM-1989-sri-*.txt'), 'Tismăneanu': [P.tokenize(tism.read_text(encoding='utf8'))]}
    def m(nume, var, control, **k):
        s = [p for d in G[nume] for p in pasaje(T, d, **k)]
        for prag in (PRAGURI if control == 'C1' else (12,)):
            ac = acoperire([p for p in s if min(p[1] - p[0], p[3] - p[2]) >= prag]); x = len(ac & sus)
            yield dict(control=control, varianta=f'{nume}, {prag} cuvinte' if control == 'C1' else var, cuvinte=len(ac), pondere=pr(len(ac) / len(T), 2), pondere_I_VII=pr(x / n1, 2), pondere_rest=pr((len(ac) - x) / n2, 2))
    o = [r for g in G for r in m(g, '', 'C1', minim=8)]
    for var, k in (('strictă', dict(strict=True)), ('folosită', {}), ('largă', dict(n=5, gol=6, identice=.75))): o += m('Senat', var, 'C2', **k)
    return o


def calc_publice():
    with open(R / 'date/mentiuni_actori_rapoarte.csv', encoding='utf8') as h:
        A = [(r['actor'], r['inculpat'] == 'da', [int(r[c]) for c in ('senat_1994', 'rechizitoriu_2019_integral', 'rechizitoriu_2022')]) for r in csv.DictReader(h)]
    baza, fara, ex, unu = liste([(k, v) for _, k, v in A]); o = []
    rand = lambda var, v: o.append(dict(control='C3', varianta=var, senat=pr(v[0]), rechizitoriu_2019=pr(v[1]), rechizitoriu_2022=pr(v[2])))
    rand('lista autorului', baza)
    for nume, f in (('minim, după eliminarea unei persoane', min), ('maxim, după eliminarea unei persoane', max)): rand(nume, [f(x[c] for x in fara) for c in range(3)])
    for k, nume in enumerate(('2,5% din liste', 'mediana listelor', '97,5% din liste')): rand(nume, [interval([x[c] for x in ex])[k] for c in range(3)])
    for (nume, k, _), v in zip([a for a in A if a[1]], unu): rand(nume, v)
    o.append(dict(control='C3', varianta='liste cu ponderea mai mare în ambele rechizitorii', senat='', rechizitoriu_2019='', rechizitoriu_2022=pr(sum(x[1] > x[0] and x[2] > x[0] for x in ex) / len(ex))))
    o.append(dict(control='C3', varianta='eliminări cu ponderea mai mare în ambele rechizitorii', senat='', rechizitoriu_2019='', rechizitoriu_2022=pr(sum(x[1] > x[0] and x[2] > x[0] for x in fara) / len(fara))))
    L = (R / 'texte/PRM-1989-wikisource-10-20dec.txt').read_text(encoding='utf8').split('\n')
    for nume, a, b in (('teleconferința', 90, 106), ('cuvântarea televizată', 107, 148)):
        c = cautare('\n'.join(L[a - 1:b])); o.append(dict(control='C4', varianta=nume, cuvinte=c['cuvinte'], gasite=c['gasite'], fara_spatii=c['fara_spatii'], apropiate=' '.join(c['apropiate'])))
    return o


CAMPURI = ['control', 'varianta', 'cuvinte', 'pondere', 'pondere_I_VII', 'pondere_rest', 'senat', 'rechizitoriu_2019', 'rechizitoriu_2022', 'gasite', 'fara_spatii', 'apropiate']


def proba():
    """Texte și cifre inventate."""
    e = []; g = random.Random(1); vocab = [f'c{k}' for k in range(5000)]; t = lambda n: [g.choice(vocab) for _ in range(n)]
    ok = lambda nume, a, b: e.append(f'{nume}: {a} în loc de {b}') if a != b else None
    A, B, X = t(400), t(400), t(20)
    a, b = A[:100] + X + A[100:], B[:200] + X + B[200:]
    ok('texte fără legătură', pasaje(A, B, minim=8), [])
    ok('pasaj identic', [p[:4] for p in pasaje(a, b)], [(100, 120, 200, 220)]); ok('identic, strict', len(pasaje(a, b, strict=True)), 1)
    Y = X[:9] + ['alt', 'cuvant'] + X[11:]; b2 = B[:200] + Y + B[200:]
    ok('două cuvinte schimbate', [p[:4] for p in pasaje(a, b2)], [(100, 120, 200, 220)]); ok('schimbate, strict', pasaje(a, b2, strict=True), [])
    Z = X[:7] + t(5) + X[12:]; b3 = B[:200] + Z + B[200:]
    ok('cinci schimbate', pasaje(a, b3), []); ok('cinci schimbate, larg', len(pasaje(a, b3, n=5, gol=6, identice=.6)), 1); ok('larg, sub trei sferturi', pasaje(a, b3, n=5, gol=6, identice=.8), [])
    ok('sub prag', pasaje(A[:100] + X[:11] + A[100:], b), [])
    ok('acoperire', len(acoperire([(0, 10, 0, 0, 0), (5, 12, 0, 0, 0)])), 12)
    ok('distanța', [distanta('terorist', 'terorist'), distanta('tororist', 'terorist'), distanta('turist', 'terorist') > 1], [0, 1, True])
    c = cautare('Acești tero riști și un Terorist, un tororist.'); ok('căutarea', (c['gasite'], c['fara_spatii'], c['apropiate']), (1, 2, ['tororist']))
    baza, fara, ex, unu = liste([(True, [1, 5, 5]), (True, [1, 5, 5]), (False, [8, 10, 10]), (False, [10, 10, 10])])
    ok('lista', [round(x, 4) for x in baza], [.1, .3333, .3333]); ok('fără o persoană', sorted(round(x[0], 4) for x in fara), [.1667, .2]); ok('un inculpat', round(unu[0][0], 4), .05); ok('intervalul', interval(list(range(1000))), (25, 500, 974))
    print('controale_text.py --proba:', 'în regulă' if not e else '\n'.join(e)); return bool(e)


def main():
    pub, ext = calc_publice(), calc_externe()
    vechi = list(csv.DictReader(open(TABEL, encoding='utf8'))) if TABEL.exists() else []
    if '--scrie' in sys.argv:
        if ext is None: sys.exit('Lipsesc textele din texte_externe/.')
        with open(TABEL, 'w', encoding='utf8', newline='') as h:
            w = csv.DictWriter(h, CAMPURI, restval='', lineterminator='\n'); w.writeheader(); w.writerows(ext + pub)
        vechi = list(csv.DictReader(open(TABEL, encoding='utf8')))
    nou = [{c: str(r.get(c, '')) for c in CAMPURI} for r in (ext or []) + pub]
    comp = vechi if ext else [r for r in vechi if r['control'] in ('C3', 'C4')]
    dif = [(x, y) for x, y in zip(comp, nou) if x != y]
    if len(comp) != len(nou) or dif: sys.exit(f'date/controale_text.csv nu corespunde calculului: {len(comp)} și {len(nou)} rânduri; {dif[:2]}')
    print('CONTROALELE PROCEDEELOR DE TEXT (capitolele 12–14)')
    for r in vechi: print(' ', ' | '.join(f'{c}={r[c]}' if c not in ('control', 'varianta') else r[c] for c in CAMPURI if r[c]))


if __name__ == '__main__': sys.exit(proba() if '--proba' in sys.argv else main())
