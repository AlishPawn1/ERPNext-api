#!/usr/bin/env python3
"""Build a small JSON index of files in `openapi_doctypes/`.

Run this from the repo root to create `openapi_doctypes/index.json` which
`index.html` will try to load for populating the spec selector.

Usage:
  ./scripts/build_openapi_index.py
"""
import os
import json
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    d = root / "openapi_doctypes"
    out = d / "index.json"
    items = []
    if not d.exists():
        print(f"Directory {d} not found. Run this from the repo root.")
        return

    for fname in sorted(os.listdir(d)):
        if not fname.lower().endswith(".json"):
            continue
        name = os.path.splitext(fname)[0]
        items.append({"name": name, "file": f"openapi_doctypes/{fname}"})

    with open(out, "w", encoding="utf-8") as fh:
        json.dump(items, fh, indent=2, ensure_ascii=False)

    print(f"Wrote {out} with {len(items)} entries")


if __name__ == "__main__":
    main()
