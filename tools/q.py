# -*- coding: utf-8 -*-
# ko-map/index.tsv uzerinden hedefli arama — 600 KB dosyayi context'e almadan sorgu
# Kullanim:
#   python tools/q.py genie                 -> tum alanlarda arama (kelime)
#   python tools/q.py --key KO_FNC_MSGRECV  -> key eslesmesi
#   python tools/q.py --prefix KO_OPC_      -> on ek
#   python tools/q.py --cat KO_OFF genie
#   python tools/q.py --limit 50 genie      -> sonuc siniri (varsayilan 25)
#   python tools/q.py --full genie          -> tam yorum satirini yaz
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "ko-map" / "index.tsv"


def load():
    rows = []
    with INDEX.open(encoding="utf-8") as f:
        next(f, None)
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 5:
                parts += [""] * (5 - len(parts))
            rows.append(
                {
                    "line": parts[0],
                    "cat": parts[1],
                    "key": parts[2],
                    "value": parts[3],
                    "note": parts[4],
                }
            )
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("term", nargs="?", default="", help="metin arama (case-insensitive)")
    ap.add_argument("--key", default=None, help="key icinde gecen ifade")
    ap.add_argument("--prefix", default=None, help="key on eki")
    ap.add_argument("--cat", default=None, help="kategori filtresi (KO_PTR, KO_OFF, KO_FNC, KO_VFT, KO_OPC, KO_X3, STRUCT, KO_MISC)")
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--full", action="store_true", help="yorumun tamamini yaz")
    ap.add_argument("--value-only", action="store_true", help="sadece key=value yaz")
    args = ap.parse_args()

    if not INDEX.exists():
        print("index yok, once: python tools/build_index.py", file=sys.stderr)
        return 1

    term = args.term.lower()
    out = []
    for r in load():
        if args.cat and r["cat"].lower() != args.cat.lower():
            continue
        if args.prefix and not r["key"].startswith(args.prefix):
            continue
        if args.key and args.key.lower() not in r["key"].lower():
            continue
        if term:
            hay = (r["key"] + " " + r["value"] + " " + r["note"]).lower()
            if term not in hay:
                continue
        out.append(r)

    for r in out[: args.limit]:
        if args.value_only:
            print(f"{r['key']}={r['value']}")
            continue
        note = r["note"]
        if not args.full and len(note) > 180:
            note = note[:177] + "..."
        print(f"[{r['cat']}] {r['key']}={r['value']}")
        if note:
            print(f"    {note}")
    if len(out) > args.limit:
        print(f"... {len(out) - args.limit} sonuc daha (--limit {len(out)} ile tamamini gor)")
    if not out:
        print("eslesme yok")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
