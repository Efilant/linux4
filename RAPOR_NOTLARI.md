# Rapor Notları

Raporu hazırlarken ekran görüntülerini `images/1.png`, `images/2.png` şeklinde kaydedin ve rapora aynı sırayla ekleyin.

1. Proje klasör yapısı: `Dockerfile`, `docker-compose.yml`, `app/`, `images/`, `README.md` ve rapor dosyası görünsün.
2. `Dockerfile`: Python image, çalışma dizini, bağımlılık kurulumu, dosya kopyalama ve başlatma komutu görünsün.
3. `docker-compose.yml`: `web`, `db`, `minio`, portlar, environment değişkenleri ve named volume'lar görünsün.
4. `docker compose up --build`: servislerin başarıyla başladığı terminal çıktısı görünsün.
5. `docker compose ps`: üç servisin çalıştığı görünsün.
6. Ana sayfa: `localhost:8000` adres çubuğu görünsün.
7. Resim yükleme formu: başlık, açıklama ve dosya seçme alanları görünsün.
8. Başarılı yükleme sonrası sayfa: başarı mesajı veya yüklenen resim görünsün.
9. Detay sayfası: resim, başlık, açıklama, dosya adı, boyut, tür, MinIO object key ve tarih görünsün.
10. MinIO Console: `images` bucket'ı ve yüklenen object görünsün.
11. PostgreSQL metadata: şu komutun çıktısı görünsün:

```bash
docker compose exec db psql -U imagerepo -d imagerepo -c "select title, original_filename, content_type, size, object_key, uploaded_at from repository_image;"
```

12. Volume kalıcılığı: `docker compose down` ardından `docker compose up --build` çalıştırıp kayıtların korunduğunu gösterin.
13. `docker volume ls`: `postgres_data` ve `minio_data` volume'ları görünsün.
14. `docker compose down`: servislerin düzgün kapandığı terminal çıktısı görünsün.
