# Generated for the YZM322 Docker Compose Image Repository assignment.

from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Image",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=120, verbose_name="Başlık")),
                ("description", models.TextField(blank=True, verbose_name="Açıklama")),
                ("original_filename", models.CharField(max_length=255, verbose_name="Orijinal dosya adı")),
                ("content_type", models.CharField(max_length=120, verbose_name="Dosya türü")),
                ("size", models.PositiveIntegerField(verbose_name="Dosya boyutu")),
                ("object_key", models.CharField(max_length=512, unique=True, verbose_name="MinIO object key")),
                ("uploaded_at", models.DateTimeField(auto_now_add=True, verbose_name="Yüklenme tarihi")),
            ],
            options={
                "ordering": ["-uploaded_at"],
            },
        ),
    ]
