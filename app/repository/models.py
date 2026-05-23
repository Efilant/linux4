from django.db import models


class Image(models.Model):
    title = models.CharField("Başlık", max_length=120)
    description = models.TextField("Açıklama", blank=True)
    original_filename = models.CharField("Orijinal dosya adı", max_length=255)
    content_type = models.CharField("Dosya türü", max_length=120)
    size = models.PositiveIntegerField("Dosya boyutu")
    object_key = models.CharField("MinIO object key", max_length=512, unique=True)
    uploaded_at = models.DateTimeField("Yüklenme tarihi", auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]

    def __str__(self):
        return self.title

    @property
    def size_kb(self):
        return round(self.size / 1024, 2)
