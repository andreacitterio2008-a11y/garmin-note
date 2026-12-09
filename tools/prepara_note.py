#!/usr/bin/env python3
"""Trasforma i file .txt in note JSON, mantenendo le cartelle come categorie."""
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

PAGE_CHARS = 1200  # caratteri per pagina (1000-1500 va bene)


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s or "nota"


def split_pages(text, limit=PAGE_CHARS):
    text = text.replace("\r\n", "\n").replace("\r", "\n").strip()
    text = re.sub(r"\n{3,}", "\n\n", text)
    pages = []
    while len(text) > limit:
        cut = -1
        # preferisce spezzare a fine paragrafo, poi a fine frase, poi a capo, poi spazio
        for sep, add in (("\n\n", 0), (". ", 1), ("\n", 0), (" ", 0)):
            i = text.rfind(sep, 0, limit)
            if i >= limit * 0.4:
                cut = i + add
                break
        if cut < 0:
            cut = limit
        pages.append(text[:cut].strip())
        text = text[cut:].strip()
    if text:
        pages.append(text)
    return pages


def add_note(tree, folders, note):
    current = tree
    for title in folders:
        folder = next((item for item in current["folders"] if item["t"] == title), None)
        if folder is None:
            folder = {"kind": "folder", "t": title, "folders": [], "notes": []}
            current["folders"].append(folder)
        current = folder
    current["notes"].append(note)


def main():
    src = Path(sys.argv[1] if len(sys.argv) > 1 else "note")
    out = Path(sys.argv[2] if len(sys.argv) > 2 else "docs")
    files = sorted(src.rglob("*.txt"), key=lambda f: f.relative_to(src).as_posix().casefold())
    if not files:
        sys.exit(f"Nessun file .txt in '{src}'")

    notes_dir = out / "notes"
    if notes_dir.exists():
        shutil.rmtree(notes_dir)
    notes_dir.mkdir(parents=True)

    index = {"folders": [], "notes": []}
    used = set()
    for f in files:
        title = f.stem
        relative = f.relative_to(src)
        key = relative.with_suffix("").as_posix()
        base = slug(key)
        nid, k = base, 2
        while nid in used:
            nid, k = f"{base}-{k}", k + 1
        used.add(nid)

        pages = split_pages(f.read_text(encoding="utf-8"))
        d = notes_dir / nid
        d.mkdir()
        for n, p in enumerate(pages):
            (d / f"{n}.json").write_text(
                json.dumps({"t": p}, ensure_ascii=False), encoding="utf-8")
        add_note(index, relative.parts[:-1], {
            "kind": "note",
            "id": nid,
            "t": title,
            "p": len(pages)
        })
        print(f"{relative.as_posix()}: {len(pages)} pagine")

    (out / "index.json").write_text(
        json.dumps(index, ensure_ascii=False), encoding="utf-8")
    (out / ".nojekyll").write_text("")
    print(f"\nFatto. Pubblica la cartella '{out}' su GitHub Pages.")


if __name__ == "__main__":
    main()
