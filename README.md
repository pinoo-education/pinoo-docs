# Pinoo Dokümanları

Pinoo Moto, Pinoo ESP32, Pinoo Pi ve IoT Pinoo dokümanlarının kaynağı. Site [Zensical](https://zensical.org) ile derlenir ve GitHub Pages'te yayınlanır:
https://pinoo-education.github.io/pinoo-docs/

## Yapı

- `docs/tr/`: Türkçe sayfalar (`moto/`, `esp32/`, `pi/`, `iot/`)
- `zensical.tr.toml`: Türkçe derlemenin ayarları. Her dilin kendi ayar dosyası vardır (`zensical.en.toml`, `zensical.fr.toml`).
- `root/index.html`: Site kökünden `/tr/`'ye yönlendirme
- `tools/`: GitBook'tan aktarım betikleri

## Yerelde önizleme

```bash
python -m venv .venv
.venv/Scripts/activate      # Linux/macOS: source .venv/bin/activate
pip install zensical==0.1.4
zensical serve -f zensical.tr.toml
```

Tarayıcıda http://localhost:8000 adresini aç.

## Yayın

`main` dalına gönderilen her değişiklik GitHub Actions ile otomatik derlenip yayınlanır (`.github/workflows/docs.yml`).
