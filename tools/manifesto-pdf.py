#!/usr/bin/env python3
"""Build a PDF from an architecture Markdown note (default: manifesto.md).

Needs pandoc and Google Chrome (or Chromium). Mermaid is loaded from the jsDelivr CDN at render time.
Usage: python3 docs/architecture/tools/manifesto-pdf.py [path/to/note.md]   (writes the .pdf next to it)
"""
import html, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(ROOT, "manifesto.md")
OUT = os.path.splitext(SRC)[0] + ".pdf"
CHROMES = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
           shutil.which("google-chrome") or "", shutil.which("chromium") or "", "/opt/pw-browsers/chromium"]
WL = r"\[\[[^\]]+\]\]"


def for_print(s):
    s = re.sub(r"^---\n.*?\n---\n", "", s, flags=re.S)                          # front matter
    s = re.sub(r"^> Notes:.*\n\n?", "", s, flags=re.M)                          # note pointers
    s = re.sub(r" ?\((?:\s*(?:see\s*)?" + WL + r"\s*(?:[,·;]|and)?\s*)+\)", "", s)  # (only links)
    s = re.sub(r"\s*(Detail|See):?\s[^*\n]*\*", "*", s)                         # caption pointers
    s = re.sub(r"\[\[[^\]|]+\|([^\]]+)\]\]", r"\1", s)                          # [[x|label]]
    s = re.sub(r"\[\[([^\]#]+)(#[^\]]*)?\]\]", lambda m: m.group(1).split("/")[-1].replace("-", " "), s)
    return s


CSS = """
@page { size: A4; margin: 18mm 16mm; }
body { font-family: -apple-system, "Helvetica Neue", Arial, sans-serif; font-size: 10.5pt; line-height: 1.5; color: #1d1d1f; }
h1 { font-size: 24pt; margin: 0 0 6pt; }
h2 { font-size: 15pt; margin-top: 20pt; border-bottom: 1px solid #ddd; padding-bottom: 3pt; break-after: avoid; }
h3 { font-size: 12pt; break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 8pt 0; font-size: 9pt; break-inside: avoid; }
th, td { border: 1px solid #d0d0d0; padding: 4pt 6pt; vertical-align: top; text-align: left; }
th { background: #f3f3f5; }
code { font-family: Menlo, monospace; font-size: 9pt; background: #f3f3f5; padding: 0 2pt; }
.mermaid { text-align: center; margin: 10pt 0; break-inside: avoid; }
.mermaid svg { max-width: 100%; max-height: 115mm; }
li { margin: 2pt 0; }
img { max-width: 100%; }
pre { background: #f6f6f8; padding: 6pt 8pt; font-size: 8pt; white-space: pre-wrap; break-inside: avoid; }
pre code { background: none; padding: 0; }
"""


def main():
    chrome = next((c for c in CHROMES if c and os.path.exists(c)), None)
    if not shutil.which("pandoc") or not chrome:
        sys.exit("needs pandoc and Chrome/Chromium")
    with tempfile.TemporaryDirectory() as tmp:
        md = os.path.join(tmp, "m.md")
        text = open(SRC).read()
        t = re.search(r"^# (.+)$", text, flags=re.M)
        title = html.escape(t.group(1) if t else "Document")
        open(md, "w").write(for_print(text))
        body = subprocess.run(["pandoc", md, "-f", "gfm", "-t", "html5"], capture_output=True, text=True, check=True).stdout
        body = re.sub(r'<pre (?:class|lang)="mermaid"><code>(.*?)</code></pre>', r'<div class="mermaid">\1</div>', body, flags=re.S)
        page = os.path.join(tmp, "m.html")
        open(page, "w").write(
            f'<!DOCTYPE html><html><head><meta charset="utf-8"><base href="file://{os.path.dirname(SRC)}/"><title>{title}</title>'
            f"<style>{CSS}</style></head><body>{body}"
            '<script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>'
            '<script>mermaid.initialize({startOnLoad:false,theme:"neutral"});mermaid.run();</script></body></html>')
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--virtual-time-budget=20000", "--print-to-pdf=" + OUT, "file://" + page],
                       check=True, capture_output=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
