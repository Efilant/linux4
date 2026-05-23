#!/bin/sh
set -e

python - <<'PY'
import os
import time

from minio import Minio
from minio.error import S3Error
import psycopg2

for attempt in range(30):
    try:
        psycopg2.connect(
            dbname=os.environ["POSTGRES_DB"],
            user=os.environ["POSTGRES_USER"],
            password=os.environ["POSTGRES_PASSWORD"],
            host=os.environ.get("POSTGRES_HOST", "db"),
            port=os.environ.get("POSTGRES_PORT", "5432"),
        ).close()
        break
    except psycopg2.OperationalError:
        time.sleep(1)
else:
    raise SystemExit("PostgreSQL servisine baglanilamadi.")

for attempt in range(30):
    try:
        client = Minio(
            os.environ.get("MINIO_ENDPOINT", "minio:9000"),
            access_key=os.environ["MINIO_ACCESS_KEY"],
            secret_key=os.environ["MINIO_SECRET_KEY"],
            secure=os.environ.get("MINIO_SECURE", "0") == "1",
        )
        client.bucket_exists(os.environ.get("MINIO_BUCKET", "images"))
        break
    except S3Error:
        break
    except Exception:
        time.sleep(1)
else:
    raise SystemExit("MinIO servisine baglanilamadi.")
PY

python manage.py migrate --noinput
python manage.py collectstatic --noinput
gunicorn config.wsgi:application --bind 0.0.0.0:8000
