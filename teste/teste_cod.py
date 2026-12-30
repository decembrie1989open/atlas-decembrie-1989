"""Testul formei codului: programele și testele rămân ușor de citit.

Nu verifică ce calculează un program, ci numai cum este scris. Modulul este încărcat de ruleaza.py;
nu se rulează separat.
"""

import ast
import io
import re
import tokenize

from comun import RADACINA, test

LUNGIME_MAXIMA = 100
# O funcție mai lungă de atât are nevoie de o explicație (docstring).
RANDURI_FARA_EXPLICATIE = 12
INSTRUCTIUNI_COMPUSE = (
    ast.If,
    ast.For,
    ast.While,
    ast.With,
    ast.Try,
    ast.ExceptHandler,
    ast.FunctionDef,
    ast.ClassDef,
)


def randuri_din_siruri(sursa):
    """Rândurile ocupate de texte: șabloane HTML și CSS, adrese, mesaje. Un text nu se poate rupe
    oriunde, deci lungimea lui nu se verifică."""
    randuri = set()
    inceputuri = []
    for element in tokenize.generate_tokens(io.StringIO(sursa).readline):
        tip = tokenize.tok_name[element.type]
        if tip == "STRING":
            randuri.update(range(element.start[0], element.end[0] + 1))
        elif tip == "FSTRING_START":
            inceputuri.append(element.start[0])
        elif tip == "FSTRING_END":
            randuri.update(range(inceputuri.pop(), element.end[0] + 1))
    return randuri


def randuri_din_explicatii(arbore):
    """Rândurile explicațiilor (docstring). Ele se pot rupe oriunde, deci nu sunt exceptate."""
    randuri = set()
    for nod in ast.walk(arbore):
        if isinstance(nod, (ast.Module, ast.ClassDef, ast.FunctionDef)) and ast.get_docstring(nod):
            explicatie = nod.body[0]
            randuri.update(range(explicatie.lineno, explicatie.end_lineno + 1))
    return randuri


def randuri_prea_lungi(sursa, arbore):
    """Rândurile peste limită, în afara textelor."""
    texte = randuri_din_siruri(sursa) - randuri_din_explicatii(arbore)
    return [
        f"rândul {numar} are {len(rand)} de caractere"
        for numar, rand in enumerate(sursa.split("\n"), 1)
        if len(rand) > LUNGIME_MAXIMA and numar not in texte
    ]


def instructiuni_pe_acelasi_rand(sursa, arbore):
    """Două instrucțiuni despărțite prin „;” sau corpul unui „if” scris pe rândul condiției."""
    erori = []
    for nod in ast.walk(arbore):
        for camp in ("body", "orelse", "finalbody"):
            corp = getattr(nod, camp, None)
            if not isinstance(corp, list):
                continue
            for prima, a_doua in zip(corp, corp[1:]):
                if prima.end_lineno == a_doua.lineno:
                    erori.append(f"rândul {a_doua.lineno} are două instrucțiuni")
        if isinstance(nod, INSTRUCTIUNI_COMPUSE) and nod.body[0].lineno == nod.lineno:
            erori.append(f"rândul {nod.lineno} are și condiția, și instrucțiunea")
    # „else” și „finally” nu au un nod al lor în arborele programului
    texte = randuri_din_siruri(sursa)
    for numar, rand in enumerate(sursa.split("\n"), 1):
        if numar not in texte and re.match(r"\s*(else|finally):\s*[^\s#]", rand):
            erori.append(f"rândul {numar} are și condiția, și instrucțiunea")
    return erori


def are_explicatie(functie):
    """Explicația (docstring) sau, la un test, titlul lui din @test."""
    titluri = [
        decorator
        for decorator in functie.decorator_list
        if isinstance(decorator, ast.Call) and getattr(decorator.func, "id", None) == "test"
    ]
    return bool(titluri) or ast.get_docstring(functie) is not None


def functii_greu_de_urmarit(arbore):
    """Funcții fără nume propriu sau, dacă sunt lungi, fără explicație."""
    erori = []
    for nod in ast.walk(arbore):
        if isinstance(nod, ast.Assign) and isinstance(nod.value, ast.Lambda):
            erori.append(f"rândul {nod.lineno}: o funcție „lambda” primește nume; se scrie cu def")
        if not isinstance(nod, ast.FunctionDef):
            continue
        if nod.name == "_":
            erori.append(f"rândul {nod.lineno}: funcția nu are nume")
        randuri = nod.end_lineno - nod.lineno + 1
        if randuri > RANDURI_FARA_EXPLICATIE and not are_explicatie(nod):
            erori.append(f"{nod.name} are {randuri} de rânduri și nicio explicație")
    return erori


@test("Programele și testele sunt scrise pentru a fi citite")
def forma_codului():
    """Aplică regulile de formă tuturor fișierelor Python publicate."""
    erori = []
    for director in ("scripturi", "teste"):
        for cale in sorted((RADACINA / director).glob("*.py")):
            sursa = cale.read_text(encoding="utf8")
            arbore = ast.parse(sursa)
            gasite = (
                randuri_prea_lungi(sursa, arbore)
                + instructiuni_pe_acelasi_rand(sursa, arbore)
                + functii_greu_de_urmarit(arbore)
            )
            if ast.get_docstring(arbore) is None:
                gasite.insert(0, "nu are explicație la început")
            erori += [f"{director}/{cale.name}: {eroare}" for eroare in gasite]
    return erori
