# -*- coding: utf-8 -*-
# ko-2640-offsets.txt -> kategorize dosyalar + indeks + okunabilir parcalar
# Kullanim: python tools/build_index.py
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "ko-2640-offsets.txt"
OUT = ROOT / "ko-map"
CHUNK_CHARS = 40000  # read_files ~47k char siniri altinda kal

CATEGORY_RULES = [
    ("KO_PTR", re.compile(r"^KO_PTR_")),
    ("KO_OFF", re.compile(r"^KO_OFF_")),
    ("KO_VFT", re.compile(r"^KO_VFT_")),
    ("KO_FNC", re.compile(r"^KO_FNC_")),
    ("KO_OPC", re.compile(r"^KO_OPC_")),
    ("KO_X3", re.compile(r"^KO_X3_")),
    ("KO_MISC", re.compile(r"^(KO_SND_|KO_KEY_|KO_RCV_|KO_UPDATE_|KO_FNC|KO_)")),
    ("STRUCT", re.compile(r"^(PARTY_|MEMBER_OFF_)")),
]

LINE_RE = re.compile(r"^([A-Z0-9_]+)=(.*?)\s*(?:;(.*))?$")


def categorize(key: str) -> str:
    for name, rx in CATEGORY_RULES:
        if rx.search(key):
            return name
    return "STRUCT"


def main() -> None:
    lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()
    out_dir = OUT
    chunks_dir = OUT / "chunks"
    out_dir.mkdir(exist_ok=True)
    chunks_dir.mkdir(exist_ok=True)

    entries = []  # dicts: line, key, value, note, category
    section_lines = {}  # line no -> section header text (context)

    current_section = ""
    for idx, raw in enumerate(lines, start=1):
        stripped = raw.strip()
        if stripped.startswith(";"):
            text = stripped.lstrip(";").strip()
            if text.startswith("---") or set(text) <= {"="}:
                pass
            if text and not set(text) <= {"="}:
                current_section = text
            continue
        m = LINE_RE.match(stripped)
        if not m:
            continue
        key, value, note = m.group(1), m.group(2).strip(), (m.group(3) or "").strip()
        cat = categorize(key)
        entries.append(
            {
                "line": idx,
                "key": key,
                "value": value,
                "note": note,
                "category": cat,
                "section": current_section,
            }
        )

    # 1) kategori dosyalari (orijinal satir duzeni korunur)
    by_cat = {}
    for e in entries:
        by_cat.setdefault(e["category"], []).append(e)

    for cat, items in by_cat.items():
        body = []
        last_section = None
        for e in items:
            if e["section"] != last_section:
                body.append("")
                body.append("; " + e["section"])
                last_section = e["section"]
            body.append(f"{e['key']}={e['value']}" + (f" ; {e['note']}" if e["note"] else ""))
        (out_dir / f"{cat}.txt").write_text("\n".join(body).strip() + "\n", encoding="utf-8")

    # 2) okunabilir parcalar (read_files 47k char siniri icin)
    for cat, items in by_cat.items():
        part = 1
        buf = []
        size = 0
        header = f"; === {cat} ===\n"
        for e in items:
            ln = f"{e['key']}={e['value']}" + (f" ; {e['note']}" if e["note"] else "") + "\n"
            if size + len(ln) > CHUNK_CHARS and buf:
                (chunks_dir / f"{cat}_{part:02d}.txt").write_text(header + "".join(buf), encoding="utf-8")
                part += 1
                buf, size = [], 0
            buf.append(ln)
            size += len(ln)
        if buf:
            (chunks_dir / f"{cat}_{part:02d}.txt").write_text(header + "".join(buf), encoding="utf-8")

    # 3) indeksler
    (out_dir / "index.json").write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding="utf-8")
    with (out_dir / "index.tsv").open("w", encoding="utf-8") as f:
        f.write("line\tcategory\tkey\tvalue\tnote\n")
        for e in entries:
            note = e["note"].replace("\t", " ")
            f.write(f"{e['line']}\t{e['category']}\t{e['key']}\t{e['value']}\t{note}\n")

    stats = {cat: len(items) for cat, items in sorted(by_cat.items(), key=lambda kv: -len(kv[1]))}
    print("entries:", len(entries))
    for k, v in stats.items():
        print(f"  {k:8s} {v}")


if __name__ == "__main__":
    main()
