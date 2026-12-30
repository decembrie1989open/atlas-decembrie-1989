"""Rulează o singură dată, în paralel, scripturile ale căror rezultate sunt comparate de teste."""

import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import cod
import nume_protejate
from comun import ARE_TEXTE_EXTERNE, RADACINA

# Scripturile cu rezultat de referință în teste/referinta/
CU_REFERINTA = [
    "teste_v4.py",
    "extrage_fragmente.py",
    "experimente_v4.py",
    "analyze_macro_hypotheses.py",
    "exemple_metodologie.py",
    "controale_text.py",
    "controale_statistice.py",
    "controale_documentare.py",
    "repetare_ipoteza1.py",
    "analyze_pillar2_pillar3.py",
]
DE_AUDIT = ["audit_citate.py", "audit_corpus.py"]
CU_PROBA = [
    program.name
    for program in sorted((RADACINA / "scripturi").glob("*.py"))
    if "--proba" in cod.siruri(program).split("\n")
]
ARGUMENTE = {"teste_v4.py": ["date/teste_v4"]}

# Durata întregii suite depinde de cele mai lente, deci ele pornesc primele.
LENTE = ["analyze_pillar2_pillar3.py", "experimente_v4.py", "analyze_macro_hypotheses.py"]


def ruleaza(script, *argumente):
    return subprocess.run(
        [sys.executable, "-B", str(RADACINA / "scripturi" / script), *argumente],
        cwd=RADACINA,
        capture_output=True,
        text=True,
    )


def cele_lente_intai(scripturi):
    return sorted(scripturi, key=lambda s: LENTE.index(s) if s in LENTE else len(LENTE))


def cauta_nume_protejate():
    """Aparițiile numelor protejate în fișierele publice; None dacă lista lipsește."""
    lista = nume_protejate.lista()
    if not lista:
        return None
    return nume_protejate.director(nume_protejate.Cautare(lista))


with ThreadPoolExecutor(6) as executor:
    in_curs = {
        script: executor.submit(ruleaza, script, *ARGUMENTE.get(script, []))
        for script in cele_lente_intai(CU_REFERINTA + DE_AUDIT)
    }
    probe_in_curs = {
        script: executor.submit(ruleaza, script, "--proba") for script in cele_lente_intai(CU_PROBA)
    }
    nume_in_curs = executor.submit(cauta_nume_protejate)
    # Numărul citatelor verificate de un cititor care are numai repository-ul public.
    fara_externe = None
    if ARE_TEXTE_EXTERNE:
        fara_externe = executor.submit(ruleaza, "audit_citate.py", "--fara-externe")

REZULTATE = {script: rulare.result() for script, rulare in in_curs.items()}
REZULTATE_PROBE = {script: rulare.result() for script, rulare in probe_in_curs.items()}
NUME_GASITE = nume_in_curs.result()
CITATE_FARA_EXTERNE = (
    fara_externe.result() if fara_externe else REZULTATE["audit_citate.py"]
).stdout
