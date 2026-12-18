#!/usr/bin/env python3
"""Search the bundled honeypot library (library/honeypots.json, derived from awesome-honeypots).

Standard library only. Read-only: it never downloads, installs or runs anything.

usage:
  python scripts/library.py categories                 # every category with its entry count
  python scripts/library.py search ssh                 # entries whose name/description/category match all words
  python scripts/library.py search "web wordpress" --limit 5
  python scripts/library.py search mysql --json        # machine-readable output
  python scripts/library.py category "Honeytokens"     # everything in one category

Matches are candidates, not recommendations: verify a project's maintenance, licence and security
history at its source before suggesting it (see references/route-library.md).
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "library", "honeypots.json")


def load(path=DATA):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def label(e):
    parts = [e["section"], e["category"], e.get("subcategory", "")]
    return " / ".join(p for p in parts if p)


def haystack(e):
    return " ".join([e["name"], e["description"], e["section"], e["category"], e.get("subcategory", ""), e["url"]]).lower()


def search(entries, query):
    words = [w for w in query.lower().split() if w]
    hits = [e for e in entries if all(w in haystack(e) for w in words)]
    # name matches first, then category matches, then description-only matches
    def rank(e):
        n, c = e["name"].lower(), (e["category"] + " " + e.get("subcategory", "")).lower()
        return (0 if any(w in n for w in words) else 1 if any(w in c for w in words) else 2, e["name"].lower())
    return sorted(hits, key=rank)


def categories(entries):
    out = {}
    for e in entries:
        k = (e["section"], e["category"])
        out[k] = out.get(k, 0) + 1
    return out


def show(rows, as_json):
    if as_json:
        print(json.dumps(rows, indent=1, ensure_ascii=False))
        return
    for e in rows:
        d = e["description"] or "(no description in the source list)"
        print(f"- {e['name']}  [{label(e)}]\n  {e['url']}\n  {d}")
    print(f"\n{len(rows)} result(s). Candidates only: check maintenance, licence and security history before suggesting one.")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sp = p.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("search")
    s.add_argument("query")
    s.add_argument("--limit", type=int, default=15)
    s.add_argument("--json", action="store_true")
    c = sp.add_parser("category")
    c.add_argument("name")
    c.add_argument("--json", action="store_true")
    sp.add_parser("categories")
    a = p.parse_args(argv)
    entries = load()
    if a.cmd == "categories":
        for (sec, cat), n in sorted(categories(entries).items()):
            print(f"{n:4d}  {sec} / {cat}")
        print(f"\n{len(entries)} entries in total.")
    elif a.cmd == "search":
        show(search(entries, a.query)[: max(a.limit, 1)], a.json)
    else:
        want = a.name.lower()
        show([e for e in entries if e["category"].lower() == want or e.get("subcategory", "").lower() == want], a.json)
    return 0


if __name__ == "__main__":
    sys.exit(main())
