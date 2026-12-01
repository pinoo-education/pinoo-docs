# İngilizce ve Fransızca derlemeleri hazırlar.
#
# Kullanım:
#   python tools/diller.py           -> zensical.en.toml / zensical.fr.toml üretir, build/en ve build/fr klasörlerini hazırlar
#   zensical build -f zensical.en.toml
#
# Mantık:
#   - Türkçe (docs/tr) ana kaynaktır. docs/en ve docs/fr yalnız ÇEVRİLMİŞ sayfaları (ve dile özel görselleri) tutar.
#   - build/<dil> klasörü şöyle kurulur: önce docs/tr'nin tamamı kopyalanır, çevrilmemiş sayfaların başına
#     "çeviri sürüyor" notu eklenir, sonra docs/<dil> içindeki dosyalar üstüne yazılır.
#     Böylece görseller depoda bir kez durur, menü her dilde eksiksiz olur.
#   - zensical.<dil>.toml dosyası zensical.tr.toml'dan üretilir; menü başlıkları tools/nav_ceviri.json'dan çevrilir.
#     Bu yüzden menüde değişiklik yalnız zensical.tr.toml'da yapılır, sonra bu betik çalıştırılır.
import json, os, re, shutil, sys

KOK = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
TR = os.path.join(KOK, "docs", "tr")

DILLER = {
    "en": dict(
        sira=0,
        site_name="Pinoo Documentation",
        site_description="Documentation for Pinoo Moto, Pinoo ESP32, Pinoo Pi and IoT Pinoo",
        koyu="Switch to dark mode", acik="Switch to light mode",
        not_="!!! note \"Translation in progress\"\n    This page has not been translated into English yet, so you are seeing the Turkish version.\n\n",
    ),
    "fr": dict(
        sira=1,
        site_name="Documentation Pinoo",
        site_description="Documentation de Pinoo Moto, Pinoo ESP32, Pinoo Pi et IoT Pinoo",
        koyu="Passer au mode sombre", acik="Passer au mode clair",
        not_="!!! note \"Traduction en cours\"\n    Cette page n'est pas encore traduite en français : tu vois la version turque.\n\n",
    ),
}

CEVIRI = json.load(open(os.path.join(KOK, "tools", "nav_ceviri.json"), encoding="utf-8"))


def notu_ekle(metin, not_):
    """Ön bilginin (front matter) ardına, yoksa en başa notu ekler."""
    if metin.startswith("---\n"):
        son = metin.find("\n---\n", 4)
        if son != -1:
            son += 5
            # notu ilk başlığın (# ...) altına koy
            m = re.search(r"^# .*\n", metin[son:], re.M)
            if m:
                yer = son + m.end()
                return metin[:yer] + "\n" + not_ + metin[yer:]
            return metin[:son] + "\n" + not_ + metin[son:]
    m = re.search(r"^# .*\n", metin, re.M)
    if m:
        return metin[:m.end()] + "\n" + not_ + metin[m.end():]
    return not_ + metin


def klasoru_kur(dil, ayar):
    hedef = os.path.join(KOK, "build", dil)
    kaynak = os.path.join(KOK, "docs", dil)
    if os.path.isdir(hedef):
        shutil.rmtree(hedef)
    shutil.copytree(TR, hedef)
    cevrilmis = set()
    if os.path.isdir(kaynak):
        for kok, _, dosyalar in os.walk(kaynak):
            for d in dosyalar:
                tam = os.path.join(kok, d)
                goreli = os.path.relpath(tam, kaynak)
                if d.endswith(".md"):
                    cevrilmis.add(goreli.replace("\\", "/"))
    toplam = 0
    for kok, _, dosyalar in os.walk(hedef):
        for d in dosyalar:
            if not d.endswith(".md"):
                continue
            tam = os.path.join(kok, d)
            goreli = os.path.relpath(tam, hedef).replace("\\", "/")
            toplam += 1
            if goreli not in cevrilmis:
                metin = open(tam, encoding="utf-8").read()
                open(tam, "w", encoding="utf-8", newline="\n").write(notu_ekle(metin, ayar["not_"]))
    if os.path.isdir(kaynak):
        shutil.copytree(kaynak, hedef, dirs_exist_ok=True)
    print(f"{dil}: {len(cevrilmis)}/{toplam} sayfa çevrildi")


def ayar_uret(dil, ayar):
    s = open(os.path.join(KOK, "zensical.tr.toml"), encoding="utf-8").read()
    s = s.replace("# Pinoo Dokümanları — Türkçe derleme", f"# Pinoo Dokümanları — {dil.upper()} derleme (tools/diller.py ile üretildi, elle düzenleme)")
    s = s.replace("zensical serve -f zensical.tr.toml", f"python tools/diller.py && zensical serve -f zensical.{dil}.toml")
    s = s.replace("zensical build -f zensical.tr.toml   (çıktı: site/tr)", f"python tools/diller.py && zensical build -f zensical.{dil}.toml   (çıktı: site/{dil})")
    s = re.sub(r'^site_name = ".*"$', f'site_name = "{ayar["site_name"]}"', s, flags=re.M)
    s = re.sub(r'^site_description = ".*"$', f'site_description = "{ayar["site_description"]}"', s, flags=re.M)
    s = s.replace('/pinoo-docs/tr/"\ndocs_dir', f'/pinoo-docs/{dil}/"\ndocs_dir')
    s = s.replace('docs_dir = "docs/tr"', f'docs_dir = "build/{dil}"')
    s = s.replace('site_dir = "site/tr"', f'site_dir = "site/{dil}"')
    s = s.replace('edit_uri = "edit/main/docs/tr/"', f'edit_uri = "edit/main/docs/{dil}/"')
    s = s.replace('language = "tr"', f'language = "{dil}"')
    s = s.replace('toggle.name = "Koyu temaya geç"', f'toggle.name = "{ayar["koyu"]}"')
    s = s.replace('toggle.name = "Açık temaya geç"', f'toggle.name = "{ayar["acik"]}"')

    eksik = set()

    def cevir(m):
        tr = m.group(1)
        if tr in CEVIRI:
            return '{ "' + CEVIRI[tr][ayar["sira"]].replace('"', '\\"') + '" ='
        eksik.add(tr)
        return m.group(0)

    bas = s.index("nav = [")
    son = s.index("\n]\n", bas) + 3
    s = s[:bas] + re.sub(r'\{ "((?:[^"\\]|\\.)*)" =', cevir, s[bas:son]) + s[son:]
    if eksik:
        print(f"UYARI ({dil}) çevirisi olmayan menü başlıkları:", ", ".join(sorted(eksik)))
    open(os.path.join(KOK, f"zensical.{dil}.toml"), "w", encoding="utf-8", newline="\n").write(s)


if __name__ == "__main__":
    for dil, ayar in DILLER.items():
        ayar_uret(dil, ayar)
        klasoru_kur(dil, ayar)
