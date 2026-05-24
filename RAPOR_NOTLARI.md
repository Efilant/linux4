# Rapor Notları

Raporu hazırlarken ekran görüntülerini `images/1.png`, `images/2.png` şeklinde kaydedin ve rapora aynı sırayla ekleyin.

1. Proje klasör yapısı: `Dockerfile`, `docker-compose.yml`, `app/`, `images/`, `README.md` ve rapor dosyası görünsün.
2. `Dockerfile`: Python image, çalışma dizini, bağımlılık kurulumu, dosya kopyalama ve başlatma komutu görünsün.
3. `docker-compose.yml`: `web`, `db`, `minio`, portlar, environment değişkenleri ve named volume'lar görünsün.

   **Rapor altı açıklama metni (3.png):**

   Bu ekran görüntüsü, çok servisli Docker Compose yapılandırmasını ve ödevin 3. maddesinde istenen bileşenleri göstermektedir.

   **Üç servis:** Dosyada `web` (Django uygulaması), `db` (PostgreSQL) ve `minio` (nesne depolama) servisleri tanımlanmıştır. `web` kendi `Dockerfile` dosyası ile build edilir; `db` ve `minio` resmi image'larla çalışır.

   **Port yönlendirmeleri:** Varsayılan olarak `web` servisi `${WEB_PORT:-8000}:8000` ile dışarıdan erişilebilir. `db` servisi host üzerinde `${POSTGRES_PORT_ON_HOST:-5432}:5432` portuna açılmıştır. `minio` servisi API için `${MINIO_API_PORT:-9000}:9000`, yönetim konsolu (MinIO Console) için `${MINIO_CONSOLE_PORT:-9001}:9001` portlarıyla dışarıya yönlendirilmiştir.

   **Environment değişkenleri:** `web` servisinde Django ve veritabanı/MinIO bağlantı ayarları `environment` bloğunda tanımlanmıştır. `db` servisinde `POSTGRES_DB`, `POSTGRES_USER` ve `POSTGRES_PASSWORD` ile veritabanı oluşturulur. `minio` servisinde `MINIO_ROOT_USER` ve `MINIO_ROOT_PASSWORD` ile erişim bilgileri yapılandırılır. Değerler `${...}` sözdizimi ile `.env` dosyasından okunabilir; örnek değerler `.env.example` dosyasında verilmiştir.

   **Servis adlarıyla bağlantı:** Web uygulaması PostgreSQL ve MinIO'ya `localhost` üzerinden değil, Compose ağındaki servis adlarıyla bağlanır. `POSTGRES_HOST: db` satırı veritabanına `db` servisi üzerinden, `MINIO_ENDPOINT: minio:9000` satırı ise MinIO'ya `minio` servisi üzerinden erişildiğini gösterir. `depends_on` ile `web` servisi, `db` için sağlık kontrolü (`service_healthy`, `pg_isready` healthcheck) ve `minio` için başlatma (`service_started`) tamamlanmadan ayağa kalkmaz.

   **Named volume kullanımı:** PostgreSQL verileri `postgres_data` volume'u ile `/var/lib/postgresql/data` dizinine, MinIO'daki bucket ve resim dosyaları `minio_data` volume'u ile `/data` dizinine kalıcı olarak yazılır. Dosya sonundaki `volumes:` bölümünde bu named volume'lar tanımlanmıştır; container silinip yeniden oluşturulsa bile veriler korunur.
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
