#!/usr/bin/env python3
"""Testele de regresie ale studiului: verifică dacă o modificare a stricat ceva ce era stabilit.

  python3 -B teste/ruleaza.py                 înaintea fiecărui commit
  python3 -B teste/ruleaza.py --publicare     și înaintea publicării (adaugă textul site-ului,
                                              PDF-ul și versiunile)
  python3 -B teste/ruleaza.py --actualizeaza  acceptă noile rezultate și trimiteri ca referință;
                                              numai după verificare
  --fara-externe      omite ceea ce cere textele nepublicate în repository (texte_externe/)
  --fara-lista-nume   numai pe GitHub: lista numelor protejate nu este publică

Testele constată schimbarea, nu adevărul: o cifră greșită, dar neschimbată, trece.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import OPTIUNI, TESTE  # noqa: E402

# Fiecare modul își înregistrează testele la import, în ordinea de mai jos.
import teste_rezultate  # noqa: E402, F401
import teste_lucrare  # noqa: E402, F401
import teste_conducere  # noqa: E402, F401
import teste_site  # noqa: E402, F401
import teste_publicare  # noqa: E402, F401
import teste_cod  # noqa: E402, F401

ERORI_AFISATE = 15


def main():
    """Rulează testele cerute și întoarce numărul celor care nu au trecut."""
    nereusite = 0
    for nume, grup, functie in TESTE:
        if grup == "publicare" and "--publicare" not in OPTIUNI:
            continue
        erori = functie()
        if erori is None:
            stare = "[OMIS]  "
        elif erori:
            stare = "[EROARE]"
            nereusite += 1
        else:
            stare = "[OK]    "
        print(f"{stare} {nume}")
        for eroare in (erori or [])[:ERORI_AFISATE]:
            print("           -", eroare)
    if nereusite:
        print(f"\n{nereusite} teste nu au trecut.")
    else:
        print("\nToate testele au trecut.")
    return nereusite


if __name__ == "__main__":
    sys.exit(main() > 0)
