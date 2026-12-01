# Pinoo Dokümanları

Pinoo Moto, Pinoo ESP32, Pinoo Pi ve IoT Pinoo dokümanlarının kaynağı. Site [Zensical](https://zensical.org) ile derlenir ve GitHub Pages'te yayınlanır:
https://pinoo-education.github.io/pinoo-docs/

## Yapı

- `docs/tr/`: Türkçe sayfalar (`moto/`, `esp32/`, `pi/`, `iot/`). Ana kaynak budur.
- `docs/en/`, `docs/fr/`: Yalnız çevrilmiş sayfalar, Türkçedeki yollarla aynı adlarda. Görseller Türkçeden alınır.
- `zensical.tr.toml`: Türkçe derlemenin ayarları ve menü. Menü yalnız burada düzenlenir.
- `zensical.en.toml`, `zensical.fr.toml`: `tools/diller.py` ile üretilir, elle düzenlenmez. Menü başlıklarının çevirisi `tools/nav_ceviri.json`'da.
- `tools/diller.py`: `build/en` ve `build/fr` klasörlerini hazırlar. Çevrilmemiş sayfalar Türkçe kalır ve başlarına "çeviri sürüyor" notu eklenir.
- `root/index.html`: Site kökünden `/tr/`'ye yönlendirme
- `tools/`: GitBook'tan aktarım betikleri

## Yerelde önizleme

```bash
python -m venv .venv
.venv/Scripts/activate      # Linux/macOS: source .venv/bin/activate
pip install zensical==0.1.4
zensical serve -f zensical.tr.toml

# İngilizce ya da Fransızca için önce derleme klasörünü hazırla:
python tools/diller.py
zensical serve -f zensical.en.toml
```

Tarayıcıda http://localhost:8000 adresini aç.

## Yayın

`main` dalına gönderilen her değişiklik GitHub Actions ile otomatik derlenip yayınlanır (`.github/workflows/docs.yml`).
