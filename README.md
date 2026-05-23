# Image Repository

Django, PostgreSQL ve MinIO ile hazırlanmış Docker Compose tabanlı basit image repository uygulaması.

## Çalıştırma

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

- `image-repository_postgres_data`: PostgreSQL metadata kayıtları
- `image-repository_minio_data`: MinIO bucket ve resim object'leri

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
