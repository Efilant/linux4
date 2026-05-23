# linux4

YZM322 Ödev 4 — Docker Compose ile Image Repository uygulaması.  
Repo: [Efilant/linux4](https://github.com/Efilant/linux4)

## Grup Katkıları

### Elif — Flask (yükleme & liste)

`app/` altındaki Flask dosyaları:

- `app/app.py`, `app/models.py`, `app/storage.py`
- `app/templates/` (ana sayfa, yükleme formu)
- `Rapor.docx` — Ekran 6, 7, 8

### Esmanur — Django (tam entegrasyon)

Django uygulaması; liste, yükleme, detay sayfası ve indirme:

- `app/config/`, `app/repository/`
- `Dockerfile`, `docker-compose.yml`, `.env.example`

---

## Çalıştırma (Django — ana uygulama)

```bash
docker compose up --build
```

Uygulama: <http://localhost:8000>

MinIO Console: <http://localhost:9001>

MinIO kullanıcı adı: `minioadmin`

MinIO şifre: `minioadmin123`

## Servisler

- `web`: Django uygulaması, dış port `8000`
- `db`: PostgreSQL veritabanı, Compose içinde host adı `db`
- `minio`: Object storage servisi, Compose içinde host adı `minio`

## Kalıcı Volume'lar

- `linux4_postgres_data`: PostgreSQL metadata kayıtları
- `linux4_minio_data`: MinIO bucket ve resim object'leri

## Rapor İçin Faydalı Komutlar

```bash
docker compose ps
docker compose exec db psql -U imagerepo -d imagerepo -c "select title, original_filename, content_type, size, object_key, uploaded_at from repository_image;"
docker volume ls
docker compose down
```

Volume kalıcılığını göstermek için:

```bash
docker compose down
docker compose up --build
```

Bu işlemden sonra web arayüzünde yüklenen kayıtların, MinIO Console'da bucket içindeki object'in ve PostgreSQL sorgusunda metadata kaydının durduğunu ekran görüntüsüyle gösterin.
