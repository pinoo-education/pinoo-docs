# Çevrilmiş bir sayfanın yapısını Türkçe aslıyla karşılaştırır.
#
# Kullanım (depo kökünden):
#   python tools/ceviri_kontrol.py en esp32/modules/led.md [diğer/sayfa.md ...]
#   python tools/ceviri_kontrol.py fr --hepsi
#
# Denetlenenler: ön bilgi (front matter) aynı mı, kod bloğu / başlık / tablo satırı / uyarı kutusu sayıları,
# görsel yolları ve bağlantı hedefleri aynı mı, kod bloklarının içi (yorumlar hariç) aynı mı,
# ve çeviride Türkçeye özgü harf (ğ, ş, ı, İ) kalmış satır var mı.
import pathlib, re, sys

KOK = pathlib.Path(__file__).resolve().parent.parent
TR = KOK / "docs" / "tr"

KOD = re.compile(r"^```[^\n]*\n(.*?)^```", re.M | re.S)
# yalnız gerçek kod blokları karşılaştırılır (mermaid şemaları ve text blokları çevrilebilir)
GERCEK = re.compile(r"^```(?:cpp|c|arduino|python|py|ino)\b[^\n]*\n(.*?)^```", re.M | re.S)
GORSEL = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
BAGLANTI = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)")
TURKCE = re.compile(r"[ğĞşŞıİ]")


def on_bilgi(metin):
    if metin.startswith("---\n"):
        son = metin.find("\n---\n", 4)
        if son != -1:
            return metin[: son + 5]
    return ""


def kod_govdesi(blok):
    # yorumları ve dize içlerini çıkar; geriye kalan kod aynı olmalı
    satirlar = []
    blok = re.sub(r"/\*.*?\*/", "", blok, flags=re.S)  # /* ... */ blok yorumları
    for s in blok.splitlines():
        s = re.sub(r"//.*$|#.*$", "", s)
        s = re.sub(r'"[^"]*"', '""', s)
        s = re.sub(r"'[^']*'", "''", s)
        s = s.strip()
        if s:
            satirlar.append(s)
    return satirlar


def say(metin):
    govde = KOD.sub("", metin)
    return {
        "kod bloğu": len(KOD.findall(metin)),
        "başlık": len(re.findall(r"^#{1,6} ", govde, re.M)),
        "tablo satırı": len(re.findall(r"^\s*\|", govde, re.M)),
        "uyarı kutusu": len(re.findall(r"^\s*(!!!|\?\?\?)", govde, re.M)),
    }


def denetle(dil, goreli):
    sorunlar = []
    tr_yol, ce_yol = TR / goreli, KOK / "docs" / dil / goreli
    if not ce_yol.exists():
        return [f"çeviri yok: docs/{dil}/{goreli}"]
    tr, ce = tr_yol.read_text(encoding="utf-8"), ce_yol.read_text(encoding="utf-8")
    if on_bilgi(tr) != on_bilgi(ce):
        sorunlar.append("ön bilgi (front matter) farklı")
    a, b = say(tr), say(ce)
    for k in a:
        if a[k] != b[k]:
            sorunlar.append(f"{k} sayısı farklı: tr={a[k]} {dil}={b[k]}")
    if sorted(GORSEL.findall(tr)) != sorted(GORSEL.findall(ce)):
        sorunlar.append("görsel yolları farklı")
    bt = sorted(x.split("#")[0] for x in BAGLANTI.findall(KOD.sub("", tr)))
    bc = sorted(x.split("#")[0] for x in BAGLANTI.findall(KOD.sub("", ce)))
    if bt != bc:
        sorunlar.append(f"bağlantı hedefleri farklı: eksik={sorted(set(bt)-set(bc))} fazla={sorted(set(bc)-set(bt))}")
    for i, (kt, kc) in enumerate(zip(GERCEK.findall(tr), GERCEK.findall(ce)), 1):
        if kod_govdesi(kt) != kod_govdesi(kc):
            sorunlar.append(f"{i}. kod bloğunun kodu değişmiş (yalnız yorumlar ve dizeler çevrilebilir)")
    for n, satir in enumerate(KOD.sub("", ce).splitlines(), 1):
        if TURKCE.search(satir) and "](" not in satir:
            sorunlar.append(f"Türkçe kalmış olabilir: {satir.strip()[:90]}")
            break
    if "Translation in progress" in ce or "Traduction en cours" in ce:
        sorunlar.append("'çeviri sürüyor' notu sayfaya girmiş")
    return sorunlar


if __name__ == "__main__":
    dil = sys.argv[1]
    sayfalar = sys.argv[2:]
    if sayfalar == ["--hepsi"]:
        sayfalar = sorted(p.relative_to(TR).as_posix() for p in TR.rglob("*.md"))
    toplam = 0
    for s in sayfalar:
        for sorun in denetle(dil, s):
            print(f"{s}: {sorun}")
            toplam += 1
    print("Sorun yok." if not toplam else f"{toplam} sorun.")
