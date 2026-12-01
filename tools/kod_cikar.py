# Doküman sayfalarındaki tam Arduino kodlarını (setup() içeren cpp/arduino blokları) derleme testi için
# ayrı sketch klasörlerine çıkarır.
#
# Kullanım (depo kökünden):
#   python tools/kod_cikar.py <docs/tr altındaki klasör> <hedef klasör>
#   ör. python tools/kod_cikar.py esp32 C:/temp/esp32-kodlar
import pathlib, re, sys

KOK = pathlib.Path(__file__).resolve().parent.parent
kaynak = KOK / "docs" / "tr" / sys.argv[1]
hedef = pathlib.Path(sys.argv[2])
BLOK = re.compile(r"^```(?:cpp|arduino)[^\n]*\n(.*?)^```", re.M | re.S)

n = 0
for p in sorted(kaynak.rglob("*.md")):
    for i, m in enumerate(BLOK.finditer(p.read_text(encoding="utf-8")), 1):
        kod = m.group(1)
        if "void setup" not in kod:
            continue
        ad = re.sub(r"[^a-zA-Z0-9]", "_", p.relative_to(kaynak).with_suffix("").as_posix()) + f"_{i}"
        k = hedef / ad
        k.mkdir(parents=True, exist_ok=True)
        (k / (ad + ".ino")).write_text(kod, encoding="utf-8")
        n += 1
        print(ad)
print(n, "kod çıkarıldı")
