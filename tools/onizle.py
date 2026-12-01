# Üç dili derleyip yayındaki adres yapısıyla (/pinoo-docs/tr/, /en/, /fr/) yerel önizleme klasörü hazırlar.
#
# Kullanım (depo kökünden):
#   python tools/onizle.py
#   python -m http.server 8010 -d build/onizleme
#   Tarayıcıda: http://localhost:8010/pinoo-docs/
import pathlib, shutil, subprocess, sys

KOK = pathlib.Path(__file__).resolve().parent.parent
PY = sys.executable
ZENSICAL = pathlib.Path(PY).with_name("zensical.exe" if sys.platform == "win32" else "zensical")

subprocess.run([PY, str(KOK / "tools" / "diller.py")], check=True, cwd=KOK)
for dil in ["tr", "en", "fr"]:
    subprocess.run([str(ZENSICAL), "build", "--clean", "-f", f"zensical.{dil}.toml"], check=True, cwd=KOK)

hedef = KOK / "build" / "onizleme"
if hedef.exists():
    shutil.rmtree(hedef)
shutil.copytree(KOK / "site", hedef / "pinoo-docs")
shutil.copy(KOK / "root" / "index.html", hedef / "pinoo-docs" / "index.html")
print("Hazır:", hedef, "->", "http://localhost:8010/pinoo-docs/")
