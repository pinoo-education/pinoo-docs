"""Aktarım sonrası kontrol: kırık görsel ve bağlantılar, GitBook kalıntıları.

Kullanım (depo kökünden):  python tools/kontrol.py [tr|en|fr]
"""
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Dil verilirse (en, fr) tools/diller.py ile hazırlanan build/<dil> klasörü taranır.
import sys
DOCS = ROOT / "build" / sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != "tr" else ROOT / "docs" / "tr"

problems = []
pages = sorted(DOCS.rglob("*.md"))
for page in pages:
    text = page.read_text(encoding="utf-8")
    rel = page.relative_to(DOCS).as_posix()
    body = re.sub(r"(?ms)^([ \t]*)(```|~~~).*?^\1\2[ \t]*$", "", text)   # kod bloklarını atla
    body = re.sub(r"`[^`\n]+`", "", body)
    for pat, name in [(r"\{%", "GitBook etiketi"), (r"\.gitbook/", ".gitbook yolu"),
                      (r"gitbook\.io", "GitBook adresi"), (r"<figure(?! class=\"pinoo-video-dosya\")", "figure etiketi"),
                      (r"(?<![\\\w])\\[_*#&\"]", "kaçış karakteri")]:
        for m in re.finditer(pat, body):
            line = body[: m.start()].count("\n") + 1
            problems.append(f"{rel}:{line}: {name}")
    for m in re.finditer(r'(!?)\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)', body):
        target = m.group(2)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path = urllib.parse.unquote(target.split("#")[0])
        if not path:
            continue
        resolved = (page.parent / path).resolve()
        if not resolved.exists():
            kind = "görsel" if m.group(1) else "bağlantı"
            problems.append(f"{rel}: kırık {kind}: {target}")

print(f"{len(pages)} sayfa tarandı.")
for p in problems:
    print("  -", p)
print("Sorun yok." if not problems else f"{len(problems)} sorun.")
sys.exit(1 if problems else 0)
