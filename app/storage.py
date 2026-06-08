import os
import uuid

import boto3
from botocore.client import Config
from werkzeug.utils import secure_filename


def get_s3_client(endpoint=None):
    return boto3.client(
        "s3",
        endpoint_url=endpoint or os.environ["MINIO_ENDPOINT"],
        aws_access_key_id=os.environ["MINIO_ROOT_USER"],
        aws_secret_access_key=os.environ["MINIO_ROOT_PASSWORD"],
        config=Config(signature_version="s3v4"),
        region_name=os.environ.get("MINIO_REGION", "us-east-1"),
    )


def ensure_bucket():
    client = get_s3_client()
    bucket = os.environ["MINIO_BUCKET"]
    buckets = [item["Name"] for item in client.list_buckets().get("Buckets", [])]
    if bucket not in buckets:
        client.create_bucket(Bucket=bucket)


def upload_file(file_storage):
    client = get_s3_client()
    bucket = os.environ["MINIO_BUCKET"]
    original_name = secure_filename(file_storage.filename or "upload.bin")
    object_key = f"{uuid.uuid4().hex}_{original_name}"

    file_storage.stream.seek(0)
    client.upload_fileobj(
        file_storage.stream,
        bucket,
        object_key,
        ExtraArgs={"ContentType": file_storage.content_type or "application/octet-stream"},
    )
    return object_key


def generate_presigned_url(object_key, expires_in=3600):
    public_endpoint = os.environ.get("MINIO_PUBLIC_ENDPOINT", os.environ["MINIO_ENDPOINT"])
    client = get_s3_client(endpoint=public_endpoint)
    bucket = os.environ["MINIO_BUCKET"]
    return client.generate_presigned_url(
        "get_object",
        Params={"Bucket": bucket, "Key": object_key},
        ExpiresIn=expires_in,
    )


def get_file_object(object_key):
    client = get_s3_client()
    bucket = os.environ["MINIO_BUCKET"]
    return client.get_object(Bucket=bucket, Key=object_key)
