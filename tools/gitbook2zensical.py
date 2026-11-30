"""GitBook (Git Sync) depolarını Zensical sayfalarına çevirir.

Kullanım (depo kökünden):
    python tools/gitbook2zensical.py

Kaynaklar `_kaynak/<urun>` klasöründe (git klonları) olmalıdır. Betik yeniden
çalıştırılabilir: `docs/tr/<urun>/` klasörlerini baştan üretir ve
`zensical.tr.toml` içindeki gezinme (nav) bölümünü günceller.
"""
from __future__ import annotations

import html
import pathlib
import re
import shutil
import sys
import unicodedata
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_kaynak"
OUT = ROOT / "docs" / "tr"
TOML = ROOT / "zensical.tr.toml"

PRODUCTS = [
    # (klasör, sekme adı, kaynak klasör)
    ("moto", "Pinoo Moto", "moto"),
    ("esp32", "Pinoo ESP32", "esp32"),
    ("pi", "Pinoo Pi", "pi"),
    ("iot", "IoT Pinoo", "iot"),
]

# IoT Pinoo'dan yalnız platform sayfaları alınır; kart ve proje sayfaları ESP32'ye taşındı.
IOT_KEEP = {
    "README.md",
    "nedir/iot-nedir.md",
    "nedir/iot.pinoo.io-nedir/README.md",
    "nedir/iot.pinoo.io-nedir/gosterge-paneli-nedir-nasil-olusturulur.md",
    "nedir/iot.pinoo.io-nedir/rule-chain-nedir-nasil-olusturulur.md",
    "nedir/iot.pinoo.io-nedir/alarm-nedir-nasil-olusturulur.md",
    "nedir/iot.pinoo.io-nedir/cihaz-nedir-nasil-olusturulur.md",
}

# Bu ürünlerde videolar kaldırılır (2026-11-29 kararı); "IoT Videoları" sayfaları da aktarılmaz.
NO_VIDEO = {"esp32", "iot", "pi"}
NO_VIDEO_FOLDERS = ("iot-videolari/",)

# GitBook'ta yayınlanmamış ama aktarılacak ek sayfalar: (ürün, hedef yol, kaynak dosya, bölüm adı)
EXTRA_PAGES = [
    ("moto", "ornek-projeler/bluetooth-kumandali-4x4-araba.md",
     ROOT.parent / "moto-taslak" / "sayfalar" / "ornek-projeler" / "bluetooth-kumandali-4x4-araba.md",
     "Örnek Projeler"),
]

# Elle yazılan (GitBook'ta olmayan) bölümler: dönüştürücü bu klasörleri silmez, menüde ürünün en üstüne koyar.
# (ürün, klasör, menü başlığı, [(menü adı, dosya), ...])
HANDWRITTEN = [
    ("esp32", "quick-start", "Hızlı Başlangıç", [
        ("Başlarken", "index.md"),
        ("1. Kartını Tanı", "meet-the-board.md"),
        ("2. Bloklarla İlk Kod", "blocks.md"),
        ("3. Bloklarla İlk Modül", "blocks-module.md"),
        ("4. Arduino IDE'yi Kur", "install.md"),
        ("5. Kartı Bilgisayara Bağla", "connect.md"),
        ("6. İlk Metin Kodun", "first-code.md"),
        ("7. Metin Kodla Modül", "first-module.md"),
    ]),
]

# Aktarılan sayfalara eklenecek notlar (Türkçe kaynak yolu -> (konum, metin)); konum: "top" ya da "bottom"
QS_NOTE = ('!!! tip "Yeni başlıyorsan"\n\n'
           '    Kurulumu, kartı bağlamayı ve ilk kodu adım adım, resimlerle anlatan '
           '[Hızlı Başlangıç Kılavuzu]({rel}quick-start/index.md)\'nu izle.\n')
PAGE_NOTES = {
    "esp32/index.md": ("top", QS_NOTE.format(rel="")),
    "esp32/nedir/gelistirme-ortami-hazirliklari.md": ("bottom", QS_NOTE.format(rel="../")),
    "esp32/nedir/kod-nasil-yuklenir.md": ("bottom", QS_NOTE.format(rel="../")),
}

# GitBook site ve alan (space) adresleri -> ürün klasörü
SITE_URLS = {
    "https://pinoo-moto.gitbook.io/pinoo-moto": "moto",
    "https://iot-pinoo.gitbook.io/iot-pinoo-docs": "iot",
    "https://app.gitbook.com/s/zrq8uDdnGvVuVZ0Yo9vM": "moto",
    "https://app.gitbook.com/s/cyxG8c4PNtDFYYhOzu4z": "pi",
}

# GitBook sayfa kimliği bağlantıları (/pages/<id>) -> (ürün, sayfa)
PAGE_IDS = {
    "RI8YrQGtP4xAXBiAoF91": ("moto", "dahili-bilesenlerin-kullanimi/bluetooth-nedir-and-nasil-kullanilir.md"),
    "mSvxOlJ3QLA5IHg886Km": ("moto", "motorlarin-kullanimi/dc-motor-nedir-and-nasil-kullanilir.md"),
}

HINT = {
    "info": ("info", "Bilgi"),
    "warning": ("warning", "Dikkat"),
    "danger": ("danger", "Önemli"),
    "success": ("success", "Başarılı"),
}

TR_MAP = str.maketrans("çğıöşüÇĞİÖŞÜâîû", "cgiosuCGIOSUaiu")

warnings: list[str] = []


def slug_file(name: str) -> str:
    """Görsel dosya adını URL dostu yapar: küçük harf, boşluk yerine tire, parantez yok."""
    stem, dot, ext = name.rpartition(".")
    if not dot:
        stem, ext = name, ""
    s = unicodedata.normalize("NFC", stem).translate(TR_MAP).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "gorsel"
    return f"{s}.{ext.lower()}" if ext else s


# ---------------------------------------------------------------- SUMMARY

def parse_summary(path: pathlib.Path):
    """SUMMARY.md -> [(bölüm adı | None, [(başlık, yol, [alt öğeler])])]"""
    sections: list[tuple[str | None, list]] = [(None, [])]
    stack: list[tuple[int, list]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (.+)", line)
        if m or line.strip() == "***":
            # "***" ayracından sonraki öğeler bölümsüz (üst düzey) öğelerdir
            sections.append((m.group(1).strip() if m else None, []))
            stack = []
            continue
        m = re.match(r"^(\s*)\* \[(.+?)\]\((.+?)\)", line)
        if not m:
            continue
        indent = len(m.group(1).replace("\t", "  "))
        item = (m.group(2), urllib.parse.unquote(m.group(3)), [])
        while stack and stack[-1][0] >= indent:
            stack.pop()
        (stack[-1][1] if stack else sections[-1][1]).append(item)
        stack.append((indent, item[2]))
    return [s for s in sections if s[1]]


def out_rel(src_rel: str) -> str:
    """Kaynak yol -> hedef yol (README.md -> index.md)."""
    p = pathlib.PurePosixPath(src_rel)
    if p.name.lower() == "readme.md":
        p = p.with_name("index.md")
    return str(p)


# ---------------------------------------------------------------- İngilizce adresler
# Sayfa adresleri (URL) tüm dillerde aynı İngilizce yolu kullanır; yalnız dil öneki değişir
# (/tr/moto/modules/led/ <-> /en/moto/modules/led/).

EN_FOLDERS = {
    "nedir": "basics",
    "modullerin-kullanimi": "modules",
    "dahili-bilesenlerin-kullanimi": "onboard",
    "motorlarin-kullanimi": "motors",
    "pinoo-moto-ve-iot-iliskisi": "iot",
    "pinoo-pi-ve-iot-iliskisi": "iot",
    "iot-projeleri": "iot-projects",
    "iot-videolari": "iot-videos",
    "ornek-projeler": "projects",
    "iot.pinoo.io-nedir": "iot-pinoo-io",
}

# (kaynak dosya adının başı ya da tamamı için düzenli ifade, İngilizce ad); sıra önemlidir
EN_STEMS = [
    (r"^index$", "index"),
    (r"^pinooyu-internete", "wifi-provisioning"),
    (r"^buton-iot", "button-iot"),
    (r"^isik-sensoru-iot", "light-sensor-iot"),
    (r"^sicaklik-nem-sensoru-iot", "temperature-humidity-iot"),
    (r"^su-seviye-sensoru-iot", "water-level-iot"),
    (r"^toprak-nem-sensoru-iot", "soil-moisture-iot"),
    (r"^ultrasonik-mesafe-sensoru-iot", "distance-sensor-iot"),
    (r"^hava-kararirsa", "ifttt-light-at-dusk"),
    (r"^bir-dugmeye-bas", "esp-now"),
    (r"^esyalari-pinoo", "smart-objects"),
    (r"^hey-google", "google-assistant"),
    (r"^sicakliga-gore", "automation"),
    (r"^pinoodan-telefona", "phone-notifications"),
    (r"^telefonla-pinooyu", "blynk"),
    (r"^karma-proje", "mixed-project"),
    (r"^pinoo-ile-bitkimizi", "smart-plant"),
    (r"^iote-giris-1", "part-1-what-is-iot-pinoo-io"),
    (r"^iote-giris-2", "part-2-esp32-and-modules"),
    (r"^iote-giris-3", "part-3-esp32-and-iot-pinoo-io"),
    (r"^iote-giris-4", "part-4-example-projects"),
    (r"^gosterge-paneli", "dashboards"),
    (r"^rule-chain", "rule-chains"),
    (r"^alarm", "alarms"),
    (r"^cihaz", "devices"),
    (r"^iot\.pinoo\.io-ile", "use-with-iot-pinoo-io"),
    (r"^pinoo-studio-ile-iot", "use-with-iot-pinoo-io"),
    (r"gelen-veriyi", "show-data-on-iot-pinoo-io"),
    (r"^pinoo-os-ile-iot", "iot-activation"),
    (r"^iot\.pinoo\.io-nedir", "what-is-iot-pinoo-io"),
    (r"^iot-", "what-is-iot"),
    (r"^led-modulu", "led"),
    (r"^buzzer-modulu", "buzzer"),
    (r"^buton", "button"),
    (r"^hareket-sensoru", "motion-sensor"),
    (r"^egim", "tilt-sensor"),
    (r"^lcd-ekran", "lcd"),
    (r"^sicaklik-nem-sensoru", "temperature-humidity-sensor"),
    (r"^toprak", "soil-moisture-sensor"),
    (r"^su-seviye-sensoru", "water-level-sensor"),
    (r"^ultrasonik-mesafe-sensoru", "distance-sensor"),
    (r"^potansiyometre", "potentiometer"),
    (r"^isik", "light-sensor"),
    (r"^joystick", "joystick"),
    (r"^cizgi-izleme", "line-tracker"),
    (r"^role", "relay"),
    (r"kart-semasi$", "board-map"),
    (r"^pinoo-moto-nedir", "what-is-pinoo-moto"),
    (r"^pinoo-esp32-karti-nedir", "what-is-pinoo-esp32"),
    (r"^pinoo-pi-nedir", "what-is-pinoo-pi"),
    (r"^arduino-ide", "arduino-ide"),
    (r"^pinoo-boards-kutuphanesi", "pinoo-boards-library"),
    (r"^gelistirme-ortami", "setup"),
    (r"^kod-nasil-yuklenir", "upload-code"),
    (r"^raspberry-pi-imager", "raspberry-pi-imager"),
    (r"^raspberry-pi-os", "raspberry-pi-os"),
    (r"^raspberry-pi-nedir", "what-is-raspberry-pi"),
    (r"^pinoo-studio-nedir", "pinoo-studio"),
    (r"^pinoo-os-nasil-kurulur", "install-pinoo-os"),
    (r"^pinoo-os-nedir", "pinoo-os"),
    (r"^pinoo-yazilim-merkezi", "pinoo-software-center"),
    (r"^pinoo-welcome", "pinoo-welcome"),
    (r"^bluetooth-kumandali-4x4", "bluetooth-4x4-car"),
    (r"^bluetooth", "bluetooth"),
    (r"^dahili-buzzer", "buzzer"),
    (r"rgb-led", "rgb-led"),
    (r"^dahili-ir", "ir-receiver"),
    (r"^dc-girisi", "dc-input"),
    (r"^dc-motor", "dc-motor"),
    (r"^step-motor", "stepper-motor"),
    (r"^servo", "servo"),
    (r"^motor-kanal-haritasi", "channel-map"),
    (r"^sorun-giderme", "troubleshooting"),
    (r"^bluetooth-kumandali-4x4", "bluetooth-4x4-car"),
]


# Kenar çubuğu ikonları (İngilizce dosya adına göre; Material Design Icons)
ICONS = {
    "board-map": "map-outline", "what-is-pinoo-moto": "information-outline",
    "what-is-pinoo-esp32": "information-outline", "what-is-pinoo-pi": "information-outline",
    "arduino-ide": "code-braces", "pinoo-boards-library": "package-variant", "setup": "tools",
    "upload-code": "upload", "led": "led-on", "buzzer": "volume-high", "button": "gesture-tap-button",
    "motion-sensor": "motion-sensor", "tilt-sensor": "angle-acute", "lcd": "monitor",
    "temperature-humidity-sensor": "thermometer", "soil-moisture-sensor": "sprout",
    "water-level-sensor": "water", "distance-sensor": "ruler", "potentiometer": "knob",
    "light-sensor": "brightness-6", "joystick": "gamepad-variant", "line-tracker": "vector-polyline",
    "relay": "electric-switch", "rgb-led": "palette", "bluetooth": "bluetooth",
    "ir-receiver": "remote", "dc-input": "power-plug", "dc-motor": "engine",
    "stepper-motor": "cog-sync", "servo": "rotate-right", "channel-map": "sitemap",
    "troubleshooting": "wrench", "bluetooth-4x4-car": "car", "what-is-iot": "web",
    "what-is-iot-pinoo-io": "cloud-outline", "use-with-iot-pinoo-io": "cloud-sync",
    "show-data-on-iot-pinoo-io": "chart-line", "iot-activation": "power", "wifi-provisioning": "wifi",
    "button-iot": "cloud-upload", "light-sensor-iot": "cloud-upload",
    "temperature-humidity-iot": "cloud-upload", "water-level-iot": "cloud-upload",
    "soil-moisture-iot": "cloud-upload", "distance-sensor-iot": "cloud-upload",
    "automation": "robot", "google-assistant": "google-assistant", "blynk": "cellphone",
    "phone-notifications": "message-text", "esp-now": "access-point",
    "ifttt-light-at-dusk": "weather-night", "smart-objects": "home-automation",
    "smart-plant": "flower", "mixed-project": "puzzle", "dashboards": "view-dashboard",
    "rule-chains": "link-variant", "alarms": "alarm-light", "devices": "chip",
    "what-is-raspberry-pi": "raspberry-pi", "raspberry-pi-os": "raspberry-pi",
    "raspberry-pi-imager": "raspberry-pi", "pinoo-studio": "puzzle-outline", "pinoo-os": "harddisk",
    "install-pinoo-os": "download", "pinoo-software-center": "store", "pinoo-welcome": "hand-wave",
}


def page_icon(en_full: str) -> str:
    parts = en_full[:-3].split("/")
    name = parts[-1]
    if name == "index":
        if len(parts) == 2:
            return "material/hand-wave"
        return {"motors": "material/engine-outline", "iot-pinoo-io": "material/cloud"}.get(parts[-2], "material/folder-outline")
    if name.startswith("part-"):
        return "material/youtube"
    return "material/" + ICONS.get(name, "file-document-outline")


def strip_videos(text: str, product: str) -> str:
    """Video gömmelerini, video bağlantılarını, videoya değinen cümleleri ve içi boşalan başlıkları kaldırır."""
    lines = text.split("\n")
    out = []
    video_sentence = re.compile(
        r"^\s*(#+\s*)?\**\s*(Kurulum Videosu|Videoyu izleyerek|Videomuzu izleyerek|Videodaki |Yukarıdaki videoda)", re.I)
    drive_line = re.compile(r"^\s*\[https://drive\.google\.com[^\]]*\]\(https://drive\.google\.com[^)]*\)\s*$")
    MARK = "\x00VIDEO\x00"
    for ln in lines:
        if 'class="pinoo-video' in ln or video_sentence.search(ln):
            out.append(MARK)
            continue
        if product == "pi" and drive_line.match(ln):
            out.append(MARK)
            continue
        if ("iot-videos/" in ln or "iot-videolari/" in ln) and ln.lstrip().startswith(("-", "*")):
            continue
        out.append(ln)
    text = "\n".join(out)
    # yalnız "video eklenecek" diyen bilgi kutuları
    text = re.sub(r'(?m)^!!! \w+ "[^"]*"\n\n    [^\n]*video[^\n]*\n', "", text, flags=re.I)
    # yalnız video içeren bölümlerin başlıkları: başlık + (boş satır | video işareti)* + sonraki başlık/son
    text = re.sub(r"(?m)^(#{2,6}) [^\n]*\n(?:(?:[ \t]*|\x00VIDEO\x00)\n)*\x00VIDEO\x00\n(?:[ \t]*\n)*(?=(#{1,6}) |\Z)",
                  lambda m: "" if m.group(2) is None or len(m.group(2)) <= len(m.group(1)) else m.group(0),
                  text + "\n")
    text = text.replace(MARK + "\n", "").replace(MARK, "")
    return re.sub(r"\n{3,}", "\n\n", text)


def with_icon(text: str, icon: str) -> str:
    if text.startswith("---\n"):
        return text.replace("---\n", f"---\nicon: {icon}\n", 1)
    return f"---\nicon: {icon}\n---\n\n{text}"


def en_path(tr_full: str) -> str:
    """docs/tr altındaki Türkçe yol -> İngilizce yol (ör. moto/nedir/pinoo-moto-nedir.md -> moto/basics/what-is-pinoo-moto.md)."""
    parts = tr_full.split("/")
    folders = [EN_FOLDERS.get(p, p) for p in parts[:-1]]
    stem = parts[-1][:-3] if parts[-1].endswith(".md") else parts[-1]
    for pat, name in EN_STEMS:
        if re.search(pat, stem):
            stem = name
            break
    else:
        warnings.append(f"İngilizce ad tanımlı değil: {tr_full}")
    return "/".join(folders + [stem + ".md"])


def relink(text: str, tr_full: str) -> str:
    """Sayfadaki göreli .md bağlantılarını İngilizce yollara göre yeniden hesaplar."""
    import posixpath
    here_tr = posixpath.dirname(tr_full)
    here_en = posixpath.dirname(en_path(tr_full))

    def repl(m):
        target = m.group(2)
        if target.startswith(("http://", "https://", "mailto:", "#")) or ".md" not in target:
            return m.group(0)
        path, _, anchor = target.partition("#")
        resolved = posixpath.normpath(posixpath.join(here_tr, path))
        new = posixpath.relpath(en_path(resolved), here_en or ".")
        return f"{m.group(1)}({new}{'#' + anchor if anchor else ''})"
    return re.sub(r"(\[[^\]]*\])\(([^)\s]+)\)", repl, text)


# ---------------------------------------------------------------- dönüştürme

class Converter:
    def __init__(self, product: str, src_dir: pathlib.Path, page_rel: str, titles: dict[str, str],
                 known: dict[str, set[str]], first_page: dict[tuple[str, str], str]):
        self.product = product
        self.src_dir = src_dir
        self.page_rel = page_rel           # ürün içindeki hedef yol (ör. nedir/x.md)
        self.titles = titles
        self.known = known
        self.first_page = first_page
        self.depth = len(pathlib.PurePosixPath(page_rel).parts) - 1
        self.assets: dict[str, str] = {}   # kaynak -> hedef ad

    # yol yardımcıları
    def to_product_root(self) -> str:
        return "../" * self.depth

    def asset_ref(self, src: str) -> str:
        src = html.unescape(urllib.parse.unquote(src.strip()))
        if src.startswith("http"):
            name = self.remote_asset(src)
        else:
            m = re.search(r"\.gitbook/assets/(.+)$", src)
            if not m:
                warnings.append(f"{self.product}/{self.page_rel}: tanınmayan görsel yolu {src}")
                return src
            name = m.group(1)
            self.assets[name] = slug_file(name)
            name = self.assets[name]
            # tools/gorsel-guncellemeleri'nde aynı adlı (uzantısı farklı olabilir) yeni görsel varsa onu kullan
            upd = ROOT / "tools" / "gorsel-guncellemeleri" / self.product
            stem = name.rsplit(".", 1)[0]
            if upd.is_dir():
                for f in upd.iterdir():
                    if f.is_file() and f.stem == stem:
                        name = f.name
                        break
        return f"{self.to_product_root()}assets/{name}"

    def remote_asset(self, url: str) -> str:
        if "raw.githubusercontent.com" in url:
            fname = url.rsplit("/", 1)[-1]
        else:
            q = urllib.parse.urlparse(url)
            fname = urllib.parse.unquote(q.path.rsplit("/", 1)[-1])
            fname = fname.split("%2F")[-1].split("/")[-1]
        target = slug_file(fname)
        self.assets["__remote__" + url] = target
        return target

    def link(self, url: str) -> str:
        """Bağlantıyı yeni siteye göre yeniden yazar."""
        url = url.strip()
        pid = re.match(r"^/pages/(\w+)", url)
        if pid:
            if pid.group(1) in PAGE_IDS:
                prod, page = PAGE_IDS[pid.group(1)]
                return f"{'../' * (self.depth + 1)}{prod}/{page}"
            warnings.append(f"{self.product}/{self.page_rel}: bilinmeyen sayfa kimliği {url}")
            return url
        for base, prod in SITE_URLS.items():
            if url.startswith(base):
                rest = url[len(base):].strip("/")
                anchor = ""
                if "#" in rest:
                    rest, anchor = rest.split("#", 1)
                    anchor = "#" + anchor
                return self.product_link(prod, rest) + anchor
        if url.startswith(("http://", "https://", "mailto:", "#")):
            return url
        path, _, anchor = url.partition("#")
        path = urllib.parse.unquote(path)
        if path.lower().endswith("readme.md"):
            path = path[: -len("README.md")] + "index.md"
        if path.endswith(".md") and self.product == "iot":
            # IoT'den ESP32'ye taşınan sayfalar
            parts = list(pathlib.PurePosixPath(self.page_rel).parent.parts)
            for p in pathlib.PurePosixPath(path).parts:
                if p == "..":
                    parts and parts.pop()
                elif p != ".":
                    parts.append(p)
            resolved = "/".join(parts)
            if resolved not in self.known["iot"] and resolved in self.known.get("esp32", set()):
                path = "../" * (self.depth + 1) + "esp32/" + resolved
        return path + ("#" + anchor if anchor else "")

    def link_md(self, m) -> str:
        """[metin](hedef "başlık") -> [metin](yeni hedef). GitBook "mention" bağlantılarında
        metin dosya adıdır; hedef sayfanın başlığıyla değiştirilir."""
        label, target = m.group(1), m.group(2)
        new = self.link(target)
        if label.endswith(".md") and not target.startswith("http"):
            import posixpath
            base = posixpath.dirname(self.page_rel)
            resolved = posixpath.normpath(posixpath.join(base, urllib.parse.unquote(target.split("#")[0])))
            label = self.titles.get(f"{self.product}/{out_rel(resolved)}", label)
        return f"[{label}]({new})"

    def product_link(self, prod: str, rest: str) -> str:
        """Başka (ya da aynı) ürünün sayfasına göreli bağlantı."""
        cands = [f"{rest}.md", f"{rest}/index.md"] if rest else ["index.md"]
        target = next((c for c in cands if c in self.known.get(prod, set())), None)
        if target is None and rest:
            target = self.first_page.get((prod, rest))
        if target is None:
            # IoT sayfası artık ESP32'de olabilir
            if prod == "iot":
                for c in cands:
                    if c in self.known.get("esp32", set()):
                        prod, target = "esp32", c
                        break
        if target is None:
            warnings.append(f"{self.product}/{self.page_rel}: eşlenemeyen GitBook bağlantısı {prod}:{rest}")
            target = "index.md"
        up = "../" * (self.depth + 1)
        return f"{up}{prod}/{target}"

    # ana dönüştürme
    def convert(self, text: str) -> str:
        text = text.replace("\r\n", "\n")
        text = self.front_matter(text)
        # kod bloklarını koru
        blocks: list[str] = []

        def keep(m):
            blocks.append(m.group(0))
            return f"\x00CODE{len(blocks) - 1}\x00"

        text = self.pre_blocks(text)
        text = re.sub(r"(?ms)^([ \t]*)(```|~~~).*?^\1\2[ \t]*$", keep, text)
        text = re.sub(r"`[^`\n]+`", keep, text)

        text = self.hints(text)
        text = self.steppers(text)
        text = self.embeds(text)
        text = self.content_refs(text)
        text = self.figures(text)
        text = re.sub(r'(?m)^\s*<div align="[^"]*"[^>]*>\s*$\n?', "", text)
        text = re.sub(r"(?m)^\s*</div>\s*$\n?", "", text)
        text = self.md_images(text)
        text = re.sub(r'(?<!!)\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)', self.link_md, text)
        text = re.sub(r"\\([&\"])", r"\1", text)
        text = re.sub(r"\\\n", "<br>\n", text)
        # adımlar için yeniden açılan div'ler (yukarıda silinen </div> pinoo-steps'i korumak için işaret kullanılır)
        text = text.replace("\x00STEPS_OPEN\x00", '<div class="pinoo-steps" markdown>').replace("\x00STEPS_CLOSE\x00", "</div>")

        for i, b in enumerate(blocks):
            text = text.replace(f"\x00CODE{i}\x00", b)
        if "{%" in text:
            warnings.append(f"{self.product}/{self.page_rel}: çevrilmemiş GitBook etiketi kaldı")
        text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
        return text

    def front_matter(self, text: str) -> str:
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            return text
        keep = [l for l in m.group(1).splitlines() if l.startswith("description:")]
        body = text[m.end():]
        return ("---\n" + "\n".join(keep) + "\n---\n" + body) if keep else body

    def pre_blocks(self, text: str) -> str:
        def repl(m):
            lang = m.group(1) or ""
            code = re.sub(r"<[^>]+>", "", m.group(2))
            code = html.unescape(code).rstrip("\n")
            return f"```{lang}\n{code}\n```"
        return re.sub(r'(?s)<pre(?: class="language-([\w+-]+)")?[^>]*><code[^>]*>(.*?)</code></pre>', repl, text)

    def hints(self, text: str) -> str:
        pat = re.compile(r'(?ms)^[ \t]*\{% hint style="(\w+)" %\}\n?(.*?)\{% endhint %\}[ \t]*$')
        while True:
            m = pat.search(text)
            if not m:
                return text
            kind, title = HINT.get(m.group(1), ("note", "Not"))
            body = m.group(2).strip("\n")
            ind = "\n".join(("    " + l) if l.strip() else "" for l in body.splitlines())
            text = text[: m.start()] + f'!!! {kind} "{title}"\n\n{ind}\n' + text[m.end():]

    def steppers(self, text: str) -> str:
        text = re.sub(r"(?m)^[ \t]*\{% stepper %\}[ \t]*$", "\n\x00STEPS_OPEN\x00\n", text)
        text = re.sub(r"(?m)^[ \t]*\{% endstepper %\}[ \t]*$", "\n\x00STEPS_CLOSE\x00\n", text)
        text = re.sub(r"(?m)^[ \t]*\{% (?:end)?step %\}[ \t]*$", "", text)
        return text

    def embeds(self, text: str) -> str:
        def repl(m):
            url = m.group(1)
            yt = re.search(r"(?:youtu\.be/|youtube\.com/(?:watch\?v=|shorts/|embed/))([\w-]{6,})", url)
            if yt:
                cls = "pinoo-video pinoo-video--short" if "shorts/" in url else "pinoo-video"
                return (f'<div class="{cls}"><iframe src="https://www.youtube-nocookie.com/embed/{yt.group(1)}" '
                        f'title="Video" loading="lazy" allowfullscreen></iframe></div>')
            return f"[{url}]({url})"
        return re.sub(r'(?m)^[ \t]*\{% embed url="([^"]+)"[^%]*%\}[ \t]*$', repl, text)

    def content_refs(self, text: str) -> str:
        def repl(m):
            url = m.group(1)
            target = self.link(url)
            base = pathlib.PurePosixPath(self.page_rel).parent
            key = str(base / urllib.parse.unquote(url)) if not url.startswith("http") else None
            norm = None
            if key:
                parts = []
                for p in pathlib.PurePosixPath(key).parts:
                    if p == "..":
                        parts and parts.pop()
                    elif p != ".":
                        parts.append(p)
                norm = out_rel("/".join(parts))
            title = self.titles.get(f"{self.product}/{norm}") if norm else None
            if not title:
                title = re.sub(r"\[(.*?)\]\(.*", r"\1", m.group(2).strip()) or target
            return f"- :material-arrow-right-circle: [{title}]({target})"
        return re.sub(r'(?ms)^[ \t]*\{% content-ref url="([^"]+)" %\}\n(.*?)\{% endcontent-ref %\}[ \t]*$', repl, text)

    def figures(self, text: str) -> str:
        def repl(m):
            fig = m.group(0)
            src = re.search(r'src="([^"]+)"', fig)
            if not src:
                return fig
            alt = re.search(r'alt="([^"]*)"', fig)
            width = re.search(r'width="(\d+)"', fig)
            cap = re.search(r"<figcaption>(.*?)</figcaption>", fig, re.S)
            cap_text = re.sub(r"<[^>]+>", "", cap.group(1)).strip() if cap else ""
            alt_text = html.unescape(alt.group(1)) if alt and alt.group(1) else cap_text
            attrs = [f'width="{width.group(1)}"'] if width else []
            attrs.append("loading=lazy")
            out = f"\n![{alt_text}]({self.asset_ref(src.group(1))}){{ {' '.join(attrs)} }}\n"
            if cap_text:
                out += f"/// caption\n{cap_text}\n///\n"
            return out
        text = re.sub(r"(?s)<figure>.*?</figure>", repl, text)
        # figure'sız tek <img> etiketleri (ör. <div align><img ...></div>)
        text = re.sub(r'<div align="[^"]*"[^>]*>\s*(<img [^>]*>)\s*</div>', r"\1", text)
        return re.sub(r"<img [^>]*>", lambda m: repl(re.match(r"(?s).*", f"<figure>{m.group(0)}</figure>")), text)

    def md_images(self, text: str) -> str:
        def repl(m):
            src = m.group(2) or m.group(3)
            if ".gitbook/assets/" in src or src.startswith("http"):
                return f"![{m.group(1)}]({self.asset_ref(src)})"
            return m.group(0)
        return re.sub(r"!\[([^\]]*)\]\((?:<([^>]+)>|([^)\s]+))\)", repl, text)


# ---------------------------------------------------------------- ana akış

# Uzun proje başlıkları için kenar çubuğundaki kısa adlar (İngilizce dosya adına göre)
NAV_TITLES = {
    "wifi-provisioning": "Wi-Fi Bağlantısı (Provisioning)",
    "button-iot": "Buton ile Veri Gönder",
    "light-sensor-iot": "Işık Seviyesi",
    "temperature-humidity-iot": "Sıcaklık ve Nem",
    "water-level-iot": "Su Seviyesi",
    "soil-moisture-iot": "Toprak Nemi",
    "distance-sensor-iot": "Mesafe",
    "ifttt-light-at-dusk": "IFTTT ile Gece Lambası",
    "esp-now": "ESP-NOW ile Haberleşme",
    "smart-objects": "Eşyaları Akıllı Yapalım",
    "google-assistant": "Google Asistan ile Kontrol",
    "automation": "Sıcaklığa Göre Otomasyon",
    "phone-notifications": "Telefona Mesaj Gönder",
    "blynk": "Blynk ile Telefon Kontrolü",
    "mixed-project": "Karma Proje",
    "smart-plant": "Akıllı Bitki",
    "part-1-what-is-iot-pinoo-io": "1. Bölüm: iot.pinoo.io Nedir?",
    "part-2-esp32-and-modules": "2. Bölüm: ESP32 ve Modülleri",
    "part-3-esp32-and-iot-pinoo-io": "3. Bölüm: ESP32 ve iot.pinoo.io",
    "part-4-example-projects": "4. Bölüm: Örnek Projeler",
    "show-data-on-iot-pinoo-io": "Veriyi iot.pinoo.io'da Göster",
    "iot-activation": "IoT Aktivasyonu",
    "use-with-iot-pinoo-io": "iot.pinoo.io ile Kullanım",
}


def short_title(title: str, en_full: str = "") -> str:
    """Kenar çubuğu için kısa başlık: 'LED Modülü Nedir? Nasıl Kullanılır?' -> 'LED Modülü'."""
    stem = en_full.rsplit("/", 1)[-1][:-3] if en_full else ""
    if stem in NAV_TITLES:
        return NAV_TITLES[stem]
    t = re.sub(r"\s+Nedir\s*(\?|&)?\s*Nasıl (Kullanılır|Kurulur ve Kullanılır|Oluşturulur)\?$", "", title)
    t = re.sub(r"\s+Nasıl Kullanılır\?$", "", t)
    return t


def nav_item(prod: str, title: str, path: str, children: list) -> str:
    target = en_path(f"{prod}/{out_rel(path)}")
    title = short_title(title, target)
    if not children:
        return f'{{ {toml_str(title)} = "{target}" }}'
    inner = [f'"{target}"'] + [nav_item(prod, t, p, c) for t, p, c in children]
    return f'{{ {toml_str(title)} = [{", ".join(inner)}] }}'


def toml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def git_blob(sha: str) -> bytes | None:
    """GitBook'un files.gitbook.io adreslerindeki git blob'unu yerel kaynak depolardan okur."""
    import subprocess
    for _, _, src_name in PRODUCTS:
        r = subprocess.run(["git", "-C", str(SRC / src_name), "cat-file", "blob", sha],
                           capture_output=True)
        if r.returncode == 0:
            return r.stdout
    return None


def main() -> int:
    plans = []
    titles: dict[str, str] = {}
    known: dict[str, set[str]] = {}
    first_page: dict[tuple[str, str], str] = {}

    for prod, label, src_name in PRODUCTS:
        src_dir = SRC / src_name
        if not (src_dir / "SUMMARY.md").exists():
            print(f"HATA: {src_dir}/SUMMARY.md yok")
            return 1
        sections = parse_summary(src_dir / "SUMMARY.md")
        if prod == "iot":
            def filt(items):
                return [(t, p, filt(c)) for t, p, c in items if p in IOT_KEEP]
            sections = [(s, filt(items)) for s, items in sections]
            sections = [(s, i) for s, i in sections if i]
        if prod in NO_VIDEO:
            def nov(items):
                return [(t, p, nov(c)) for t, p, c in items if not p.startswith(NO_VIDEO_FOLDERS)]
            sections = [(s, nov(items)) for s, items in sections]
            sections = [(s, i) for s, i in sections if i]
        extra = [e for e in EXTRA_PAGES if e[0] == prod]
        for _, rel, path, sec in extra:
            h1 = re.search(r"(?m)^# (.+)$", path.read_text(encoding="utf-8"))
            sections.append((sec, [(h1.group(1).strip() if h1 else rel, rel, [])]))
        pages = []

        def walk(items):
            for t, p, c in items:
                pages.append((t, p))
                walk(c)
        for _, items in sections:
            walk(items)
        known[prod] = {out_rel(p) for _, p in pages}
        for t, p in pages:
            if t:
                titles[f"{prod}/{out_rel(p)}"] = t
            folder = str(pathlib.PurePosixPath(p).parent)
            first_page.setdefault((prod, folder), out_rel(p))
        plans.append((prod, label, src_dir, sections, pages, extra))

    nav = ['  { "Ana Sayfa" = "index.md" },']
    total = 0
    for prod, label, src_dir, sections, pages, extra in plans:
        dst = OUT / prod
        keep_dirs = {}
        for hp, folder, _, _ in HANDWRITTEN:
            if hp == prod and (dst / folder).is_dir():
                tmp = ROOT / ".cache" / f"elle-yazilan-{prod}-{folder}"
                if tmp.exists():
                    shutil.rmtree(tmp)
                shutil.copytree(dst / folder, tmp)
                keep_dirs[folder] = tmp
        if dst.exists():
            shutil.rmtree(dst)
        (dst / "assets").mkdir(parents=True)
        for folder, tmp in keep_dirs.items():
            shutil.copytree(tmp, dst / folder)
        extra_src = {rel: path for _, rel, path, _ in extra}
        remote: dict[str, str] = {}
        for title, rel in pages:
            src = extra_src.get(rel, src_dir / rel)
            if not src.exists():
                warnings.append(f"{prod}: kaynak sayfa yok: {rel}")
                continue
            orel = out_rel(rel)
            conv = Converter(prod, src_dir, orel, titles, known, first_page)
            text = conv.convert(src.read_text(encoding="utf-8"))
            tr_full = f"{prod}/{orel}"
            if prod in NO_VIDEO:
                text = strip_videos(text, prod)
            if tr_full in PAGE_NOTES:
                where, note = PAGE_NOTES[tr_full]
                if where == "bottom":
                    text = text.rstrip("\n") + "\n\n" + note
                else:
                    h1 = re.search(r"(?m)^# .+\n", text)
                    pos = h1.end() if h1 else 0
                    text = text[:pos] + "\n" + note + "\n" + text[pos:]
            text = relink(text, tr_full)
            text = with_icon(text, page_icon(en_path(tr_full)))
            out = OUT / en_path(tr_full)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(text, encoding="utf-8")
            total += 1
            for s, d in conv.assets.items():
                if s.startswith("__remote__"):
                    remote[s[len("__remote__"):]] = d
                    continue
                f = src_dir / ".gitbook" / "assets" / s
                if f.exists():
                    shutil.copy2(f, dst / "assets" / d)
                else:
                    warnings.append(f"{prod}/{orel}: görsel bulunamadı: {s}")
        for url, name in remote.items():
            target = dst / "assets" / name
            local = None
            if "raw.githubusercontent.com" in url:
                cand = ROOT.parent / "pinoo_sdk" / "docs" / "gorseller" / url.rsplit("/", 1)[-1]
                local = cand if cand.exists() else None
            blob = re.search(r"git-blob-([0-9a-f]{40})", url)
            if blob and not local:
                data = git_blob(blob.group(1))
                if data is not None:
                    target.write_bytes(data)
                    continue
            if local:
                shutil.copy2(local, target)
            else:
                try:
                    parts = urllib.parse.urlsplit(url)
                    safe = urllib.parse.urlunsplit(parts._replace(path=urllib.parse.quote(parts.path, safe="/~%")))
                    req = urllib.request.Request(safe, headers={"User-Agent": "pinoo-docs-migration"})
                    with urllib.request.urlopen(req, timeout=60) as r:
                        target.write_bytes(r.read())
                except Exception as e:  # noqa: BLE001
                    warnings.append(f"{prod}: uzak görsel indirilemedi {url}: {e}")

        # GitBook'tan sonra güncellenen görseller (aynı adla üzerine yazılır)
        upd = ROOT / "tools" / "gorsel-guncellemeleri" / prod
        if upd.is_dir():
            for f in upd.iterdir():
                if f.is_file():
                    shutil.copy2(f, dst / "assets" / f.name)

        # gezinme
        items = []
        for hp, folder, sec_title, pages_ in HANDWRITTEN:
            if hp == prod:
                entries = [f'{{ {toml_str(t)} = "{prod}/{folder}/{f}" }}' for t, f in pages_]
                items.append(f'{{ {toml_str(sec_title)} = [{", ".join(entries)}] }}')
        for sec, its in sections:
            entries = [nav_item(prod, t or titles.get(f"{prod}/{out_rel(p)}", p), p, c) for t, p, c in its]
            if sec is None:
                items.extend(entries)
            else:
                items.append(f'{{ {toml_str(sec.title() if sec.isupper() else sec)} = [{", ".join(entries)}] }}')
        nav.append(f'  {{ {toml_str(label)} = [\n    ' + ",\n    ".join(items) + "\n  ] },")

    # Üst menüde dış bağlantılar
    nav.append('  { "Pinoo Web Sitesi" = "https://pinoo.io" },')
    nav.append('  { "iot.pinoo.io" = "https://iot.pinoo.io" },')
    nav_block = "nav = [\n" + "\n".join(nav) + "\n]"
    toml = TOML.read_text(encoding="utf-8")
    toml, n = re.subn(r"(?ms)^nav = \[\n.*?^\]", lambda _: nav_block, toml, count=1)
    if n != 1:
        print("HATA: zensical.tr.toml içinde nav bulunamadı")
        return 1
    TOML.write_text(toml, encoding="utf-8")

    print(f"{total} sayfa yazıldı.")
    if warnings:
        print(f"{len(warnings)} uyarı:")
        for w in warnings:
            print("  -", w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
