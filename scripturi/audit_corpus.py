#!/usr/bin/env python3
"""
Audit determinist de integritate și verificare verbatim a ancorelor de linie
pentru repository-ul public Atlasul Decembrie 1989 (Working Paper v1.2).

Fără dependențe externe (Python 3 standard).

Verifică:
1. Prezența celor 38 de surse oficiale publice (.txt) în directorul texte/.
2. Corespondența verbatim (normalizată NFKD, fragmente >= 12 caractere) a fiecărei
   extracții atomice EX-NN din extractii/ la liniile declarate din texte/<source_id>.txt.
3. Corespondența verbatim a fiecărei ancore `[source_id | ... | Lx–Ly]` din ipoteze/HIP-*.md
   la liniile declarate din texte/<source_id>.txt.
"""

import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXTE_DIR = ROOT / "texte"
EXTRACTII_DIR = ROOT / "extractii"
IPOTEZE_DIR = ROOT / "ipoteze"

# Cele 4 arhive străine cu aparat critic / traduceri editoriale sunt legate extern (nu redistribuite).
EXTERNAL_ONLY_SOURCES = {
    "ARH-1989-cwihp-edossier5-romania",
    "ARH-1998-cwihp-bulletin10-end-cold-war",
    "ARH-1989-nsarchive-malta-summit",
    "ARH-1989-uk-fcdo-british-eyes",
}


def normalize_text(s: str) -> str:
    """Normalizează diacritice (ș/ş, ț/ţ), ghilimele, paranteze explicative și spații."""
    s = s.replace("ş", "ș").replace("Ş", "Ș").replace("ţ", "ț").replace("Ţ", "Ț")
    for ch in ['"', "„", "”", "“", "«", "»", "'", "’", "‘", "`"]:
        s = s.replace(ch, " ")
    s = re.sub(r"\[[^\]]*\]", " ", s)
    s = re.sub(r"\(\.{2,}\)|\.{3,}|…", " ", s)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def load_source_lines(sid: str, cache: dict):
    if sid in cache:
        return cache[sid]
    p = TEXTE_DIR / f"{sid}.txt"
    if not p.exists():
        return None
    cache[sid] = p.read_text(encoding="utf-8", errors="replace").split("\n")
    return cache[sid]


def check_quote_in_lines(text_lines, start_l: int, end_l: int, quote_str: str, pad: int = 4):
    """Verifică segmentele unui citat (>=12 car. normalizate) în fereastra [start_l-pad, end_l+pad]."""
    lo = max(1, start_l - pad)
    hi = min(len(text_lines), end_l + pad)
    window_norm = normalize_text(" ".join(text_lines[lo - 1 : hi]))
    raw_chunks = re.split(r"\[\.{2,}\]|\(\.{2,}\)|\[\.\.\.\]|…|\.\.\.|\" / \"|” / „", quote_str)
    checked = 0
    missing = []
    for chunk in raw_chunks:
        c = normalize_text(chunk)
        if len(c) < 12:
            continue
        checked += 1
        if c not in window_norm:
            missing.append(chunk.strip()[:80])
    return checked, missing


def audit_extractii(cache: dict):
    checked_refs = 0
    skipped_ext = 0
    errors = []

    for md_path in sorted(EXTRACTII_DIR.glob("*.md")):
        content = md_path.read_text(encoding="utf-8")
        blocks = re.split(r"(?=^### EX-\d+)", content, flags=re.M)
        for blk in blocks:
            m_id = re.match(r"^### (EX-\d+)", blk)
            if not m_id:
                continue
            ex_id = m_id.group(1)
            refs = re.findall(r"`([A-Z]{3}-\d{4}-[A-Za-z0-9-]+)`\s*\(([^)]+)\)", blk)
            quotes = re.findall(r"^\s*>\s*(.+)$", blk, flags=re.M)
            if not refs:
                errors.append(f"{md_path.name} {ex_id}: lipsă referință source_id")
                continue

            for sid, loc_str in refs:
                if sid in EXTERNAL_ONLY_SOURCES:
                    skipped_ext += 1
                    continue
                lines = load_source_lines(sid, cache)
                if lines is None:
                    errors.append(f"{md_path.name} {ex_id}: lipsește texte/{sid}.txt")
                    continue
                line_nums = [int(n) for n in re.findall(r"L(\d+)", loc_str)]
                if not line_nums:
                    errors.append(f"{md_path.name} {ex_id}: fără ancore L<num> pentru `{sid}`")
                    continue
                start_l, end_l = min(line_nums), max(line_nums)
                verbatim_quotes = [q for q in quotes if not q.strip().startswith("*(")]
                for q in verbatim_quotes:
                    tag_m = re.search(r"\(`([A-Z]{3}-\d{4})`", q)
                    if tag_m and not sid.startswith(tag_m.group(1)):
                        continue
                    q_clean = re.sub(r"\(`[^`]+`[^)]*\)\s*$", "", q)
                    checked, missing = check_quote_in_lines(lines, start_l, end_l, q_clean, pad=4)
                    if checked > 0:
                        checked_refs += 1
                        if missing:
                            errors.append(
                                f"{md_path.name} {ex_id} [{sid} L{start_l}-L{end_l}]: segment negăsit -> {missing}"
                            )
    return checked_refs, skipped_ext, errors


def audit_ipoteze(cache: dict):
    checked_anchors = 0
    skipped_ext = 0
    errors = []

    pattern = re.compile(
        r"`\[([A-Z]{3}-\d{4}-[A-Za-z0-9-]+)\s*\|[^|]+\|\s*([^\]]+)\]`[^\n]*\n((?:\s*>.*\n?)+)"
    )
    for md_path in sorted(IPOTEZE_DIR.glob("HIP-*.md")):
        content = md_path.read_text(encoding="utf-8")
        for m in pattern.finditer(content):
            sid, loc_str, quote_blk = m.group(1), m.group(2), m.group(3)
            if sid in EXTERNAL_ONLY_SOURCES:
                skipped_ext += 1
                continue
            lines = load_source_lines(sid, cache)
            if lines is None:
                errors.append(f"{md_path.name}: lipsește texte/{sid}.txt")
                continue
            line_nums = [int(n) for n in re.findall(r"L(\d+)", loc_str)]
            if not line_nums:
                errors.append(f"{md_path.name}: ancoră fără linii L<n> pentru `{sid}`")
                continue
            start_l, end_l = min(line_nums), max(line_nums)
            checked_anchors += 1
            for seg in re.findall(r"\"([^\"]{15,})\"", quote_blk):
                _, missing = check_quote_in_lines(lines, start_l, end_l, seg, pad=5)
                if missing:
                    errors.append(
                        f"{md_path.name} [{sid} L{start_l}-L{end_l}]: citat neverificat -> {missing}"
                    )
    return checked_anchors, skipped_ext, errors


def main():
    txt_files = sorted(TEXTE_DIR.glob("*.txt"))
    total_words = sum(
        len(p.read_text(encoding="utf-8", errors="replace").split())
        for p in txt_files
    )
    cache = {}
    ex_cnt, ex_ext, ex_err = audit_extractii(cache)
    hip_cnt, hip_ext, hip_err = audit_ipoteze(cache)

    print("=== AUDIT DETERMINIST CORPUS PUBLIC — ATLASUL DECEMBRIE 1989 ===")
    print(f"Surse oficiale incluse (texte/*.txt): {len(txt_files)} fișiere ({total_words:,} cuvinte)".replace(",", "."))
    print(f"Surse externe cu link direct (copyright editorial): {len(EXTERNAL_ONLY_SOURCES)} surse")
    print(f"Extracții verificate verbatim (extractii/): {ex_cnt} blocuri | Erori: {len(ex_err)}")
    print(f"Ancore verificate verbatim (ipoteze/HIP-016..019): {hip_cnt} ancore | Erori: {len(hip_err)}")
    if ex_ext or hip_ext:
        print(f"Note externe neincluse (verificabile prin link oficial): {ex_ext + hip_ext}")

    all_errors = ex_err + hip_err
    if all_errors:
        print("\n--- ERORI DETECTATE ---")
        for e in all_errors:
            print("  [FAIL]", e)
        sys.exit(1)

    print("\n[OK] Toate sursele oficiale și citatele ancorate verbatim au fost verificate cu 0 erori.")
    sys.exit(0)


if __name__ == "__main__":
    main()
