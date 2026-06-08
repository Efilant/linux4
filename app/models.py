import os
from datetime import datetime, timezone

import psycopg2
from psycopg2.extras import RealDictCursor


def get_connection():
    return psycopg2.connect(
        host=os.environ["POSTGRES_HOST"],
        port=os.environ.get("POSTGRES_PORT", "5432"),
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    )


def init_db():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS images (
                    id SERIAL PRIMARY KEY,
                    title VARCHAR(255) NOT NULL,
                    description TEXT,
                    filename VARCHAR(255) NOT NULL,
                    file_type VARCHAR(100) NOT NULL,
                    file_size BIGINT NOT NULL,
                    object_key VARCHAR(512) NOT NULL UNIQUE,
                    uploaded_at TIMESTAMP NOT NULL DEFAULT NOW()
                )
                """
            )
        conn.commit()


def insert_image(title, description, filename, file_type, file_size, object_key):
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                """
                INSERT INTO images (title, description, filename, file_type, file_size, object_key, uploaded_at)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                RETURNING id, title, description, filename, file_type, file_size, object_key, uploaded_at
                """,
                (
                    title,
                    description,
                    filename,
                    file_type,
                    file_size,
                    object_key,
                    datetime.now(timezone.utc),
                ),
            )
            row = cur.fetchone()
        conn.commit()
        return row


def get_all_images():
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                """
                SELECT id, title, description, filename, file_type, file_size, object_key, uploaded_at
                FROM images
                ORDER BY uploaded_at DESC
                """
            )
            return cur.fetchall()


def get_image_by_id(image_id):
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                """
                SELECT id, title, description, filename, file_type, file_size, object_key, uploaded_at
                FROM images
                WHERE id = %s
                """,
                (image_id,),
            )
            return cur.fetchone()
