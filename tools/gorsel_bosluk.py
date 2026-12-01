# Kendi satırında duran (girintisiz) bir görselin önünde ve arkasında boş satır olmasını sağlar.
# Boş satır yoksa Markdown görseli bir sonraki satırla aynı paragrafa koyar: listeler liste olarak
# tanınmaz, metin görselin yanından akar (ör. ESP32 kart şeması sayfası).
#
# Kullanım (depo kökünden):
#   python tools/gorsel_bosluk.py          -> yalnız raporlar
#   python tools/gorsel_bosluk.py --yaz    -> düzeltir
import pathlib, re, sys

KOK = pathlib.Path(__file__).resolve().parent.parent
GORSEL = re.compile(r"^!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?\s*$")
YAZ = "--yaz" in sys.argv

toplam = 0
for dil in ["tr", "en", "fr"]:
    for p in sorted((KOK / "docs" / dil).rglob("*.md")):
        satirlar = p.read_text(encoding="utf-8").split("\n")
        yeni, kod, degisti = [], False, 0
        for i, s in enumerate(satirlar):
            if s.lstrip().startswith("```"):
                kod = not kod
            if not kod and GORSEL.match(s):
                # öncesi: boş değilse ve başka bir görsel/başlık değilse boş satır ekle
                if yeni and yeni[-1].strip() and not GORSEL.match(yeni[-1]) and not yeni[-1].startswith("---"):
                    yeni.append("")
                    degisti += 1
                yeni.append(s)
                sonraki = satirlar[i + 1] if i + 1 < len(satirlar) else ""
                if sonraki.strip() and not sonraki.startswith("///") and not GORSEL.match(sonraki):
                    yeni.append("")
                    degisti += 1
                continue
            yeni.append(s)
        if degisti:
            toplam += degisti
            print(f"{p.relative_to(KOK).as_posix()}: {degisti} boş satır")
            if YAZ:
                p.write_text("\n".join(yeni), encoding="utf-8", newline="\n")
print("toplam", toplam, "(yazıldı)" if YAZ else "(yalnız rapor)")
