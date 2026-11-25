"""Convert a Hebrew (RTL) markdown file with LaTeX math and images to PDF.

Usage:  python -P הקלטות/tools/md_to_pdf.py "path/to/file.md" [out.pdf]
Pipeline: markdown -> HTML (RTL, KaTeX for $...$ / $$...$$) -> PDF via headless Edge/Chrome.
Needs internet access for the KaTeX CDN.
"""
import sys, re, pathlib, subprocess, html, urllib.parse, os
import markdown

src = pathlib.Path(sys.argv[1]).resolve()
out_pdf = pathlib.Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else src.with_suffix(".pdf")
text = src.read_text(encoding="utf-8")

# 1. protect math from the markdown processor
store = []
def keep(m):
    store.append(m.group(0))
    return f"@@MATH{len(store) - 1}@@"
text = re.sub(r"\$\$.+?\$\$", keep, text, flags=re.S)
text = re.sub(r"(?<![\\$])\$(?!\$)(.+?)(?<![\\])\$", keep, text)

body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])

# 2. restore math (escaped for HTML; KaTeX reads textContent)
def restore(m):
    s = store[int(m.group(1))]
    tag = "div" if s.startswith("$$") else "span"
    return f'<{tag} class="math" dir="ltr">{html.escape(s)}</{tag}>'
body = re.sub(r"@@MATH(\d+)@@", restore, body)

# 3. image paths -> absolute file URIs
def fix_img(m):
    p = urllib.parse.unquote(m.group(1))
    if re.match(r"^[a-z]+:", p):
        return m.group(0)
    full = (src.parent / p).resolve()
    return f'src="{full.as_uri()}"'
body = re.sub(r'src="([^"]+)"', fix_img, body)

page = f"""<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">
<title>{html.escape(src.stem)}</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js"></script>
<style>
 @page {{ size: A4; margin: 16mm 14mm; }}
 body {{ font-family: "Segoe UI", "Arial", sans-serif; font-size: 11pt; line-height: 1.55; color: #1a1a1a; }}
 h1 {{ font-size: 19pt; border-bottom: 2px solid #335; padding-bottom: 4px; }}
 h2 {{ font-size: 14.5pt; color: #223366; margin-top: 18px; page-break-after: avoid; }}
 h3 {{ font-size: 12pt; page-break-after: avoid; }}
 img {{ max-width: 100%; display: block; margin: 8px auto; border: 1px solid #ccc; page-break-inside: avoid; }}
 blockquote {{ background: #f3f5fa; border-right: 4px solid #8899cc; margin: 8px 0; padding: 6px 12px; }}
 table {{ border-collapse: collapse; margin: 8px 0; }} td, th {{ border: 1px solid #bbb; padding: 4px 8px; }}
 .math {{ unicode-bidi: isolate; }} div.math {{ text-align: center; margin: 6px 0; overflow-x: auto; }}
 hr {{ border: 0; border-top: 1px solid #ccc; margin: 14px 0; }}
 code {{ direction: ltr; unicode-bidi: isolate; }}
</style></head><body>{body}
<script>
 document.querySelectorAll('.math').forEach(function(el) {{
   var s = el.textContent, disp = s.startsWith('$$');
   s = disp ? s.slice(2, -2) : s.slice(1, -1);
   try {{ katex.render(s, el, {{displayMode: disp, throwOnError: false}}); }} catch (e) {{}}
 }});
 document.title = 'ready';
</script></body></html>"""
html_path = out_pdf.with_suffix(".html")
html_path.write_text(page, encoding="utf-8")

browsers = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe"]
exe = next(b for b in browsers if os.path.exists(b))
subprocess.run([exe, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                "--virtual-time-budget=15000", "--allow-file-access-from-files",
                f"--print-to-pdf={out_pdf}", html_path.as_uri()], check=True, timeout=180)
html_path.unlink()
print("wrote", out_pdf)
