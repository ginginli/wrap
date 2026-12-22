#!/usr/bin/env python3
"""Print the monthly AI-visibility checklist and the latest recorded run."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "ai-visibility.json").read_text(encoding="utf-8"))


def main() -> None:
    print(f"Site: {DATA['site']}")
    print(f"Cadence: {DATA['cadence']}")
    print()
    print("Ask each query in ChatGPT, Perplexity, Gemini, Copilot and Grok.")
    print("Record: mentioned, linked, cited, competitors.")
    print()
    for item in DATA["queries"]:
        print(f"- {item['query']}")
        for page in item["targetPages"]:
            print(f"    {page}")
    print()
    runs = DATA.get("runs") or []
    if not runs:
        print("No runs recorded yet.")
        return
    latest = runs[-1]
    print(f"Latest run: {latest['date']}")
    print(f"Mentioned: {latest['siteMentioned']}  Linked: {latest['siteLinked']}  Cited: {latest['siteCited']}")
    for row in latest.get("results", []):
        query = next(q["query"] for q in DATA["queries"] if q["id"] == row["id"])
        flag = "yes" if row["mentioned"] else "no"
        print(f"  [{flag}] {query}")
        print(f"      competitors: {', '.join(row.get('competitors') or [])}")


if __name__ == "__main__":
    main()
