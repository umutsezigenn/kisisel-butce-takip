# Mimari ve Veri Modeli — Kişisel Bütçe Takibi

- **Katmanlar:** Flask REST API (`src/app.py`), özet fonksiyonları, `pytest` birim testleri, GitHub Actions CI, Docker image.
- **Veri Modeli:** `id` (int), `type` (`income` | `expense`), `amount` (float), `category` (str), `note` (str).
- **İzleme:** `GET /health` sağlık kontrolü ve konteyner stdout logları.
