"""Citește programele prin structura lor, nu prin așezarea pe rânduri. Folosit de ruleaza.py.

Un text lung este împărțit în cod pe mai multe rânduri. O căutare în fișierul brut nu l-ar găsi
întreg, deci un test ar putea trece fără să fi verificat nimic. Aici șirurile sunt reunite.
"""

import ast
from pathlib import Path


def _arbore(cale, functie=None):
    arbore = ast.parse(Path(cale).read_text(encoding="utf8"))
    if functie is None:
        return arbore
    for nod in ast.walk(arbore):
        if isinstance(nod, ast.FunctionDef) and nod.name == functie:
            return nod
    raise ValueError(f"{cale} nu are funcția {functie}")


def siruri(cale, functie=None):
    """Toate șirurile din program sau dintr-o funcție a lui, fiecare întreg, câte unul pe rând."""
    gasite = []

    def aduna(nod):
        """Adaugă șirurile nodului; un f-string este un singur șir, cu „{…}” pentru valori."""
        if isinstance(nod, ast.Constant):
            if isinstance(nod.value, str):
                gasite.append(nod.value)
        elif isinstance(nod, ast.JoinedStr):
            gasite.append(
                "".join(
                    parte.value if isinstance(parte, ast.Constant) else "{…}"
                    for parte in nod.values
                )
            )
            for parte in nod.values:
                if isinstance(parte, ast.FormattedValue):
                    aduna(parte.value)
        else:
            for copil in ast.iter_child_nodes(nod):
                aduna(copil)

    aduna(_arbore(cale, functie))
    return "\n".join(gasite)


def text(cale):
    """Fișierul brut, urmat de șirurile lui întregi: pentru căutarea unei formulări."""
    return Path(cale).read_text(encoding="utf8") + "\n" + siruri(cale)


def explicatie(cale):
    """Explicația de la începutul programului."""
    return ast.get_docstring(_arbore(cale)) or ""


def valoare(cale, nume):
    """Valoarea unei constante a programului, scrisă literal la nivelul modulului."""
    for nod in _arbore(cale).body:
        if isinstance(nod, ast.Assign) and any(
            isinstance(tinta, ast.Name) and tinta.id == nume for tinta in nod.targets
        ):
            return ast.literal_eval(nod.value)
    raise ValueError(f"{cale} nu definește constanta {nume}")


def perechi(cale, functie):
    """Tuplurile unei funcții care încep cu două șiruri, ca (numărul etapei, titlul ei)."""
    return [
        (nod.elts[0].value, nod.elts[1].value)
        for nod in ast.walk(_arbore(cale, functie))
        if isinstance(nod, ast.Tuple)
        and len(nod.elts) >= 2
        and all(isinstance(x, ast.Constant) and isinstance(x.value, str) for x in nod.elts[:2])
    ]
