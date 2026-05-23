from uuid import uuid4

from django.conf import settings
from minio import Minio


def minio_client():
    return Minio(
        settings.MINIO_ENDPOINT,
        access_key=settings.MINIO_ACCESS_KEY,
        secret_key=settings.MINIO_SECRET_KEY,
        secure=settings.MINIO_SECURE,
    )


def ensure_bucket_exists(client):
    if not client.bucket_exists(settings.MINIO_BUCKET):
        client.make_bucket(settings.MINIO_BUCKET)


def upload_image(file_obj):
    client = minio_client()
    ensure_bucket_exists(client)

    extension = file_obj.name.rsplit(".", 1)[-1] if "." in file_obj.name else "bin"
    object_key = f"{uuid4()}.{extension}"
    client.put_object(
        settings.MINIO_BUCKET,
        object_key,
        file_obj,
        length=file_obj.size,
        content_type=getattr(file_obj, "content_type", "application/octet-stream"),
    )
    return object_key


def get_image_object(object_key):
    client = minio_client()
    return client.get_object(settings.MINIO_BUCKET, object_key)
