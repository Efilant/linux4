# Elif — Flask Uygulaması (Yükleme & Liste)

Bu README, Image Repository projesinde **Elif** tarafından geliştirilen Flask web uygulaması bölümünü açıklar.

## Geliştirilen Bölüm

- Resim yükleme formu (başlık, açıklama, dosya)
- Yüklenen resimlerin listelendiği ana sayfa
- MinIO üzerinde bucket oluşturma, resim yükleme ve presigned download URL
- PostgreSQL üzerinde metadata saklama

## Dosya Yapısı

```
app/
├── app.py              # Flask rotaları (ana sayfa, yükleme)
├── models.py           # PostgreSQL metadata işlemleri
├── storage.py          # MinIO entegrasyonu
├── templates/
│   ├── base.html
│   ├── index.html      # Liste sayfası
│   └── upload.html     # Yükleme formu
└── static/style.css

Dockerfile
docker-compose.yml
.env.example
requirements.txt
Elif_Flask_Rapor.docx
images/
├── 6.png               # Ana sayfa
├── 7.png               # Yükleme formu
└── 8.png               # Liste görünümü
```

## Çalıştırma

```bash
cp .env.example .env
docker compose up --build
```

Web uygulaması: http://localhost:5001

## Rapor

`Rapor.docx` dosyasında Ekran 6, 7 ve 8 ekran görüntüleri ile kısa açıklamalar yer almaktadır.
