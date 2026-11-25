"""Convert CTDAbook.pdf into per-chapter Markdown with LaTeX math.

Usage:  python -P book-text/tools/convert_book.py
Heuristic converter based on PDF font information (PyMuPDF):
  * spans in math fonts (txsy, rtxmi, rtxr, BBOLD, ...) and short italic spans -> $...$
  * smaller raised/lowered spans -> ^{...} / _{...}
  * figures are cropped to PNG in book-text/figures/
  * each page is marked with <!-- p. N --> (printed page number)
Output is good but not perfect: for a garbled formula, check the original PDF page.
"""
import pathlib, re, sys
import pymupdf

ROOT = pathlib.Path(__file__).resolve().parents[2]
PDF = ROOT / "סיכומים וספרים" / "CTDAbook.pdf"
OUT = ROOT / "book-text"
FIG = OUT / "figures"
OFFSET = 15  # printed page = pdf page - OFFSET

CHAPTERS = [  # (num, title, first printed page)
    (1, "Basics", 3), (2, "Complexes and Homology Groups", 23),
    (3, "Topological Persistence", 51), (4, "General Persistence", 93),
    (5, "Generators and Optimality", 123), (6, "Topological Analysis of Point Clouds", 147),
    (7, "Reeb Graphs", 169), (8, "Topological Analysis of Graphs", 189),
    (9, "Cover, Nerve, and Mapper", 207), (10, "Discrete Morse Theory and Applications", 235),
    (11, "Multiparameter Persistence and Decomposition", 259),
    (12, "Multiparameter Persistence and Distances", 297),
    (13, "Topological Persistence and Machine Learning", 317),
]

LIG = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl", "ˇC": "Č", "Cˇ": "Č"}

SYM = {
    "α": r"\alpha", "β": r"\beta", "γ": r"\gamma", "δ": r"\delta", "ε": r"\varepsilon", "ϵ": r"\epsilon",
    "ζ": r"\zeta", "η": r"\eta", "θ": r"\theta", "ι": r"\iota", "κ": r"\kappa", "λ": r"\lambda",
    "µ": r"\mu", "μ": r"\mu", "ν": r"\nu", "ξ": r"\xi", "π": r"\pi", "ρ": r"\rho", "σ": r"\sigma",
    "τ": r"\tau", "φ": r"\phi", "ϕ": r"\varphi", "ψ": r"\psi", "ω": r"\omega", "ℓ": r"\ell",
    "Γ": r"\Gamma", "∆": r"\Delta", "Δ": r"\Delta", "Θ": r"\Theta", "Λ": r"\Lambda", "Π": r"\Pi",
    "Σ": r"\Sigma", "Φ": r"\Phi", "Ψ": r"\Psi", "Ω": r"\Omega",
    "−": "-", "∈": r"\in", "→": r"\to", "·": r"\cdot", "′": "'", "∗": "*", "≤": r"\le", "⊆": r"\subseteq",
    "≥": r"\ge", "∞": r"\infty", "◦": r"\circ", "←": r"\leftarrow", "∥": r"\|", "•": r"\bullet",
    "∪": r"\cup", "∩": r"\cap", "⊂": r"\subset", "×": r"\times", "≺": r"\prec", "∀": r"\forall",
    "↔": r"\leftrightarrow", "∼": r"\sim", "∇": r"\nabla", "⊕": r"\oplus", "±": r"\pm", "⇒": r"\Rightarrow",
    "≃": r"\simeq", "⟨": r"\langle", "⟩": r"\rangle", "⊔": r"\sqcup", "⊤": r"\top", "≡": r"\equiv",
    "⊇": r"\supseteq", "⊃": r"\supset", "∃": r"\exists", "⪯": r"\preceq", "√": r"\sqrt", "⇔": r"\Leftrightarrow",
    "△": r"\triangle", "⌈": r"\lceil", "⌉": r"\rceil", "⌊": r"\lfloor", "⌋": r"\rfloor", "⊙": r"\odot",
    "≈": r"\approx", "↑": r"\uparrow", "⇐": r"\Leftarrow", "∂": r"\partial", "∅": r"\emptyset",
    "∖": r"\setminus", "∄": r"\nexists", "↛": r"\not\to", "≰": r"\not\le", "⪇": r"\lneq", "□": r"\square",
    "↠": r"\twoheadrightarrow", "≜": r"\triangleq", "≅": r"\cong", "≠": r"\neq", "⃗": "", "|": "|",
    "{": r"\{", "}": r"\}", "⊚": r"\circledcirc", "⃝": "", "#": r"\#", "%": r"\%", "&": r"\&",
}
TXEX = {"S": r"\bigcup", "T": r"\bigcap", "P": r"\sum", "Q": r"\prod", "L": r"\bigoplus", "F": r"\bigsqcup"}
MATH_FONT = re.compile(r"^(txsy|rtxmi|rtxr|BBOLD|EUSM|txex|CM|txmia|rtxsc|MSBM|stmary|txbsy|txsya|rtxi)")
SPACE_WORDS = re.compile(r"(\\[a-zA-Z]+)$")


def clean(t):
    for a, b in LIG.items():
        t = t.replace(a, b)
    return re.sub(r"[\x00-\x08\x0b-\x1f\x7f�]", "", t)


def latex(text, font):
    out = []
    for ch in text:
        if font.startswith("txex") and ch in TXEX:
            out.append(TXEX[ch] + " ")
        elif ch in SYM:
            s = SYM[ch]
            out.append(s + (" " if s.startswith("\\") and s[-1].isalpha() else ""))
        else:
            out.append(ch)
    s = "".join(out)
    if font.startswith("BBOLD") or font.startswith("MSBM"):
        s = re.sub(r"([A-Z])", r"\\mathbb{\1}", s)
    elif font.startswith("EUSM"):
        s = re.sub(r"([A-Z])", r"\\mathcal{\1}", s)
    return s


def is_math_span(s, italic_body=False):
    f, t = s["font"], clean(s["text"]).strip()
    if not t:
        return None
    if MATH_FONT.match(f):
        if re.fullmatch(r"(ff|fi|fl|ffi|ffl)", t):
            return False
        return True
    if "Ital" in f:
        if italic_body:
            return bool(re.fullmatch(r"[A-HJ-Zb-z][′']?", t))
        return len(t) <= 3 and bool(re.fullmatch(r"[A-Za-z0-9′']+", t)) and t.lower() not in ("a", "i", "an", "of", "is", "in", "be", "to", "or", "the", "and", "if", "it", "on", "by", "as", "at", "we", "for", "its", "not", "are", "any", "let", "all", "has", "one", "two", "can", "no", "so", "but", "say", "see", "now", "set", "map", "has", "via", "own", "new", "e.g", "i.e")
    return False


def join_math(pieces):
    out = ""
    for p in pieces:
        if out and re.search(r"\\[a-zA-Z]+$", out) and re.match(r"[A-Za-z]", p):
            out += " "
        out += p
    out = re.sub(r"(\\cdot\s*){3}", lambda m: "\\cdots ", out)
    out = out.replace(". . .", "\\dots ")
    return out


def render_line(spans):
    """Return markdown for one text line."""
    sizes = [s["size"] for s in spans if s["text"].strip()]
    if not sizes:
        return ""
    base = max(set(round(x, 1) for x in sizes), key=lambda z: sum(1 for x in sizes if round(x, 1) == z))
    base_y = next((s["origin"][1] for s in spans if round(s["size"], 1) == base), spans[0]["origin"][1])
    toks = []  # (kind, text) kind in {"m", "t", "sup", "sub"}
    ital = sum(len(s["text"].strip()) for s in spans if "Ital" in s["font"])
    italic_body = ital > 0.5 * max(1, sum(len(s["text"].strip()) for s in spans))
    prev_x1 = None
    for s in spans:
        t = clean(s["text"])
        if not t:
            continue
        if prev_x1 is not None and s["bbox"][0] - prev_x1 > 1.6 and not t.startswith(" ") and toks and not toks[-1][1].endswith(" ") and s["size"] >= base * 0.85:
            toks.append(("t", " "))
        prev_x1 = s["bbox"][2]
        small = s["size"] < base * 0.85
        if small and t.strip():
            kind = "sup" if s["origin"][1] < base_y - 0.8 else "sub"
            if toks and toks[-1][0] == kind:
                toks[-1] = (kind, toks[-1][1] + latex(t.strip(), s["font"]))
            else:
                toks.append((kind, latex(t.strip(), s["font"])))
            if t.endswith(" "):
                toks.append(("t", " "))
            continue
        m = is_math_span(s, italic_body)
        if m:
            lead = " " if t.startswith(" ") else ""
            if lead:
                toks.append(("t", " "))
            toks.append(("m", latex(t.strip(), s["font"])))
            if t.endswith(" ") and len(t.strip()) > 0:
                toks.append(("t", " "))
        else:
            style = ""
            if "Medi" in s["font"]:
                style = "b"
            elif "Ital" in s["font"] and t.strip() and not italic_body:
                style = "i"
            toks.append(("t" + style, t))
    # absorb numeric/operator glue between math tokens into math
    merged = []
    for i, (k, t) in enumerate(toks):
        merged.append([k, t])
    out, buf, in_math = [], [], False

    def flush():
        nonlocal buf
        if buf:
            raw = join_math(buf)
            m = re.sub(r"\s+", " ", raw.strip())
            if m:
                out.append("$" + m + "$" + (" " if raw[-1:].isspace() else ""))
        buf = []

    n = len(merged)
    for i, (k, t) in enumerate(merged):
        if k in ("sup", "sub"):
            prev_math = bool(buf)
            if not prev_math and k == "sup" and re.fullmatch(r"\d+", t):
                out.append(f"[^{t}]")  # footnote marker
                continue
            if not prev_math and k == "sup" and re.fullmatch(r"\*", t) is None and out and out[-1].endswith("*"):
                out.append(f"$^{{{t}}}$"); continue
            if not prev_math and out:
                # attach to the previous word -> make it math
                last = out.pop()
                w = re.search(r"(\S+)$", last)
                if w and not last.endswith("$"):
                    out.append(last[: w.start()])
                    buf.append(w.group(1))
                else:
                    out.append(last)
            buf.append(("^" if k == "sup" else "_") + "{" + t + "}")
            continue
        if k == "m":
            buf.append(t)
            continue
        # plain text: absorb glue chars if between math tokens
        if buf and k.startswith("t") and t.isspace():
            buf.append(" ")
            continue
        if buf and k.startswith("t"):
            opened = "".join(buf).count("(") - "".join(buf).count(")")
            if opened > 0 and t.startswith(")"):
                buf.append(")"); t = t[1:]
                if not t:
                    continue
            nxt_math = i + 1 < n and merged[i + 1][0] in ("m", "sup", "sub")
            if nxt_math and re.fullmatch(r"[\s0-9()\[\]+=,|/<>\-−]*", t):
                buf.append(t)  # whole glue between two math tokens
                continue
            g = re.match(r"^(\s*([0-9]+|[()\[\]+=|/<>]|[-−](?=[\s0-9]))\s*)+", t)
            after_op = re.search(r"([+=<>\-]|\\le|\\ge|\\in|\\cdot)\s*$", join_math(buf))
            if g and (after_op or not re.match(r"^\s*[0-9]+\s*[A-Za-z]", t)):
                buf.append(g.group(0).rstrip())
                t = t[len(g.group(0).rstrip()):]
                if not t:
                    continue
        flush()
        nxt = merged[i + 1][0] if i + 1 < n else ""
        opener = ""
        if nxt == "m" and k == "t" and t.endswith("("):
            t = t[:-1]
            opener = "("
        if k == "tb":
            out.append(t if not t.strip() else ("" if not t.startswith(" ") else " ") + "**" + t.strip() + "**" + (" " if t.endswith(" ") else ""))
        elif k == "ti":
            lead = " " if t.startswith(" ") else ""
            out.append(lead + "*" + t.strip() + "*" + (" " if t.endswith(" ") else ""))
        else:
            out.append(t)
        if opener:
            buf.append(opener)
    flush()
    line = "".join(out)
    line = re.sub(r"\*\*\s*\*\*", "", line).replace("****", "")
    line = re.sub(r"\*([A-Za-z])\*\$", r"$\1", line)       # *a*$, b$ -> $a, b$
    line = re.sub(r"\$\*([A-Za-z])\*(?=[,)\]}])", r"\1$", line)
    line = re.sub(r"^P\$\s*roof\$\s*\.?", "*Proof.*", line)
    line = line.replace("^{'}", "'").replace("^{''}", "''")
    line = re.sub(r"\*\*(Definition|Theorem|Remark|Lemma|Proposition|Corollary|Fact|Example|Algorithm|Observation|Claim)(\d)", r"**\1 \2", line)
    line = re.sub(r"\$\s*\$", "", line)
    line = re.sub(r"(?<=[A-Za-z])\$(?=[A-Za-z])", "$ ", line)  # not glue letters to math
    return line


def page_lines(page):
    d = page.get_text("dict")
    lines = []
    for b in d["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            sp = [s for s in l["spans"]]
            txt = "".join(s["text"] for s in sp)
            if not txt.strip():
                continue
            lines.append({"bbox": l["bbox"], "spans": sp, "text": clean(txt),
                          "size": max(s["size"] for s in sp), "font": sp[0]["font"]})
    # merge lines with same baseline (pymupdf may split a line)
    lines.sort(key=lambda L: (round(L["bbox"][3] / 3), L["bbox"][0]))
    merged = []
    for L in lines:
        if merged and abs(merged[-1]["bbox"][3] - L["bbox"][3]) < 4 and L["bbox"][0] >= merged[-1]["bbox"][2] - 2:
            M = merged[-1]
            M["spans"] = M["spans"] + L["spans"]
            M["text"] += L["text"]
            M["bbox"] = (M["bbox"][0], min(M["bbox"][1], L["bbox"][1]), L["bbox"][2], max(M["bbox"][3], L["bbox"][3]))
            M["size"] = max(M["size"], L["size"])
        else:
            merged.append(dict(L))
    return merged


def is_body(L):
    w = L["bbox"][2] - L["bbox"][0]
    return w > 250 and 10 < L["size"] < 11.5 and not L["text"].startswith("Figure")


def process_page(doc, pno, printed, figcount):
    page = doc[pno]
    lines = page_lines(page)
    # drop running header / page number
    lines = [L for L in lines if not (L["bbox"][1] < 62 and (
        "Computational Topology for Data Analysis" in L["text"] or re.fullmatch(r"\s*\d+\s*", L["text"])))]
    lines = [L for L in lines if not (L["bbox"][1] > 690 and re.fullmatch(r"\s*\d+\s*", L["text"]))]
    # figures: region between previous body line and caption
    skip = set()
    figs = {}
    for i, L in enumerate(lines):
        m = re.match(r"\s*Figure (\d+\.\d+)", L["text"])
        if not m or not (L["bbox"][0] < 110):
            continue
        top = 60
        for j in range(i - 1, -1, -1):
            if (is_body(lines[j]) and not re.match(r"\s*Figure", lines[j]["text"])) or lines[j]["size"] > 11.8:
                # skip lines that belong to previous caption
                top = lines[j]["bbox"][3]
                break
        bot = L["bbox"][1]
        if bot - top < 20:
            continue
        for j in range(len(lines)):
            if j != i and lines[j]["bbox"][1] >= top - 1 and lines[j]["bbox"][3] <= bot + 1:
                skip.add(j)
        name = f"fig{m.group(1).replace('.', '_')}.png"
        if name in figcount:
            name = name.replace(".png", f"_p{printed}.png")
        figcount.add(name)
        clip = pymupdf.Rect(80, top + 2, 532, bot - 1)
        page.get_pixmap(clip=clip, dpi=150).save(FIG / name)
        figs[i] = name
    # build paragraphs
    md = []
    para = []
    prev = None
    eq_state = {"rect": None, "n": 0, "name": None, "pos": 0}

    def end_para():
        nonlocal para
        if para:
            text = ""
            for seg in para:
                if text.endswith("-") and not text.endswith(" -") and seg[:1].islower():
                    text = text[:-1] + seg
                else:
                    text = (text + " " + seg) if text else seg
            md.append(text.strip())
        para = []

    for i, L in enumerate(lines):
        if i in skip:
            continue
        if i in figs:
            end_para()
            md.append(f"![Figure]({'figures/' + figs[i]})")
        t = L["text"].strip()
        size = L["size"]
        x0 = L["bbox"][0]
        if re.fullmatch(r"Chapter \d+", t) and size > 18:
            end_para(); prev = L; continue
        if size > 18:
            end_para(); md.append("# " + t); prev = L; continue
        if size > 13.5 and "Medi" in L["font"]:
            end_para(); md.append("## " + re.sub(r"^(\d+\.\d+)\s*", r"\1 ", t)); prev = L; continue
        if 11.8 < size <= 13.5 and "Medi" in L["font"]:
            end_para(); md.append("### " + re.sub(r"^(\d+\.\d+\.\d+)\s*", r"\1 ", t)); prev = L; continue
        rendered = render_line(L["spans"]).strip()
        math_chars = sum(len(s["text"].strip()) for s in L["spans"] if is_math_span(s) or s["size"] < size * 0.85)
        all_chars = max(1, len(t.replace(" ", "")))
        centered = x0 > 125 and L["bbox"][2] < 500
        if centered and math_chars / all_chars > 0.45 and not t.startswith("Figure"):
            end_para()
            body = rendered.replace("$", "").strip()
            r = pymupdf.Rect(88, L["bbox"][1] - 6, 524, L["bbox"][3] + 6)
            if eq_state["rect"] is not None and r.y0 - eq_state["rect"].y1 < 8:
                # continuation of the previous display block: grow the crop
                eq_state["rect"] |= r
                md.insert(eq_state["pos"], "$$" + body + "$$")
                eq_state["pos"] += 1
                page.get_pixmap(clip=eq_state["rect"], dpi=150).save(FIG / eq_state["name"])
            else:
                eq_state["n"] += 1
                name = f"eq_p{printed}_{eq_state['n']}.png"
                page.get_pixmap(clip=r, dpi=150).save(FIG / name)
                md.append("$$" + body + "$$")
                md.append(f"![נוסחה מקורית, עמ' {printed}](figures/{name})")
                eq_state.update(rect=r, name=name, pos=len(md) - 1)
            prev = L; continue
        eq_state["rect"] = None
        new_para = (prev is None or i in figs or (L["bbox"][1] - prev["bbox"][3] > 5)
                    or (x0 > 105 and x0 < 125) or re.match(r"(- |Definition|Theorem|Proposition|Lemma|Corollary|Fact|Remark|Proof|Example|Figure|•|\d+\.\s)", t)
                    or (size < 9.5 and (prev is None or prev["size"] >= 9.5)))
        if new_para:
            end_para()
        if size < 9.5 and re.match(r"^\d", t):  # footnote
            rendered = re.sub(r"^\$?\^?\{?(\d+)\}?\$?", r"[^\1]:", rendered)
            rendered = re.sub(r"^\[\^(\d+)\]:?\s*", r"[^\1]: ", rendered)
        if rendered.startswith("$\\bullet"):
            rest = rendered[len("$\\bullet"):].lstrip()
            rendered = "- " + (rest[1:].lstrip() if rest.startswith("$") else "$" + rest)
        para.append(rendered)
        prev = L
    end_para()
    return md


def main():
    FIG.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(PDF)
    last_printed = len(doc) - OFFSET
    figcount = set()
    for idx, (num, title, start) in enumerate(CHAPTERS):
        end = CHAPTERS[idx + 1][2] - 1 if idx + 1 < len(CHAPTERS) else None
        if end is None:
            # chapter 13 ends where the bibliography starts
            end = last_printed
            for p in range(start, last_printed + 1):
                if doc[p + OFFSET - 1].get_text().lstrip().startswith("Bibliography"):
                    end = p - 1
                    break
        parts = [f"# פרק {num}: {title}\n",
                 f"> **מקור:** Dey & Wang, *Computational Topology for Data Analysis* — עמודים {start}–{end} בספר "
                 f"(עמודי PDF {start + OFFSET}–{end + OFFSET} ב-`סיכומים וספרים/CTDAbook.pdf`).\n"
                 "> הומר אוטומטית. סימני `<!-- p. N -->` מציינים תחילת עמוד N בספר. "
                 "אם נוסחה נראית משובשת, יש לבדוק בעמוד המקורי ב-PDF.\n"]
        for printed in range(start, end + 1):
            pno = printed + OFFSET - 1
            md = process_page(doc, pno, printed, figcount)
            parts.append(f"\n<!-- p. {printed} -->\n")
            if md and md[0].startswith("# ") and printed == start:
                md = md[1:]  # chapter title already present
            parts.append("\n\n".join(md))
        (OUT / f"ch{num:02d}.md").write_text("\n".join(parts) + "\n", encoding="utf-8")
        print(f"ch{num:02d}: pages {start}-{end}")


if __name__ == "__main__":
    main()
