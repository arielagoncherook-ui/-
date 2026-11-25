"""Build book-text/index.md from the headings in ch01.md..ch13.md.
Usage: python -P book-text/tools/make_index.py
"""
import pathlib, re

OUT = pathlib.Path(__file__).resolve().parents[1]
rows = ["# אינדקס הספר — Computational Topology for Data Analysis (Dey & Wang)\n",
        "מספרי העמודים הם **עמודי הספר המודפסים**. עמוד ב-PDF = עמוד בספר + 15.\n",
        "| פרק | קובץ | עמודים |", "|---|---|---|"]
details = []
for f in sorted(OUT.glob("ch[0-9][0-9].md")):
    text = f.read_text(encoding="utf-8")
    title = text.splitlines()[0].lstrip("# ").strip()
    pages = [int(p) for p in re.findall(r"<!-- p\. (\d+) -->", text)]
    rows.append(f"| {title} | [{f.name}]({f.name}) | {pages[0]}–{pages[-1]} |")
    details.append(f"\n## {title} — [{f.name}]({f.name}) (עמ' {pages[0]}–{pages[-1]})\n")
    page = pages[0]
    for line in text.splitlines():
        m = re.match(r"<!-- p\. (\d+) -->", line)
        if m:
            page = int(m.group(1))
        elif re.match(r"## \d+\.\d+ ", line):
            details.append(f"- **{line[3:].strip()}** — עמ' {page}")
        elif re.match(r"### \d+\.\d+\.\d+ ", line):
            details.append(f"  - {line[4:].strip()} — עמ' {page}")
        elif re.match(r"\*\*(Definition|Theorem) \d+\.\d+", line):
            name = re.match(r"\*\*((?:Definition|Theorem) \d+\.\d+)\*\*\s*(\([^)]*\))?", line)
            if name:
                details.append(f"    - {name.group(1)} {name.group(2) or ''} — עמ' {page}".rstrip())
(OUT / "index.md").write_text("\n".join(rows + ["\n---"] + details) + "\n", encoding="utf-8")
print("index.md written")
