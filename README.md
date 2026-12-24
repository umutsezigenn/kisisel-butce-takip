# Kişisel Bütçe ve Harcama Takibi (DevOps Projesi)

## Temel Fonksiyonlar
1. Gelir ekleme (`POST /transactions` - `income`)
2. Gider ekleme (`POST /transactions` - `expense`)
3. Kayıt silme (`DELETE /transactions/<id>`)
4. Aylık özet ve bütçe aşım kontrolü (`GET /transactions`)
5. Sağlık kontrolü (`GET /health`)

## Kurulum ve Test
pip install -r requirements.txt
pytest -v

## Docker
docker build -t budget-tracker:latest .
docker run -p 5000:5000 budget-tracker:latest
