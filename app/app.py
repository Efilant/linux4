import os
import time

from flask import Flask, Response, flash, redirect, render_template, request, url_for
from werkzeug.utils import secure_filename

from models import get_all_images, get_image_by_id, init_db, insert_image
from storage import ensure_bucket, get_file_object, upload_file

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret-key")

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp", "bmp"}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def wait_for_services(max_retries=30, delay=2):
    for _ in range(max_retries):
        try:
            init_db()
            ensure_bucket()
            return
        except Exception:
            time.sleep(delay)
    init_db()
    ensure_bucket()


@app.route("/")
def index():
    images = get_all_images()
    return render_template("index.html", images=images)


@app.route("/images/<int:image_id>")
def detail(image_id):
    image = get_image_by_id(image_id)
    if not image:
        flash("Resim bulunamadı.", "error")
        return redirect(url_for("index"))
    return render_template("detail.html", image=image)


@app.route("/images/<int:image_id>/file")
def image_file(image_id):
    image = get_image_by_id(image_id)
    if not image:
        return "Resim bulunamadı.", 404

    minio_object = get_file_object(image["object_key"])
    disposition = "attachment" if request.args.get("download") == "1" else "inline"
    return Response(
        minio_object["Body"].read(),
        mimetype=image["file_type"],
        headers={
            "Content-Disposition": f'{disposition}; filename="{image["filename"]}"',
        },
    )


@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        file = request.files.get("file")

        if not title:
            flash("Başlık alanı zorunludur.", "error")
            return redirect(url_for("upload"))

        if not file or file.filename == "":
            flash("Lütfen bir resim dosyası seçin.", "error")
            return redirect(url_for("upload"))

        if not allowed_file(file.filename):
            flash("Yalnızca resim dosyaları yüklenebilir.", "error")
            return redirect(url_for("upload"))

        filename = secure_filename(file.filename)
        file.stream.seek(0, os.SEEK_END)
        file_size = file.stream.tell()
        file.stream.seek(0)

        object_key = upload_file(file)
        image = insert_image(
            title=title,
            description=description,
            filename=filename,
            file_type=file.content_type or "application/octet-stream",
            file_size=file_size,
            object_key=object_key,
        )

        flash("Resim başarıyla yüklendi.", "success")
        return redirect(url_for("detail", image_id=image["id"]))

    return render_template("upload.html")


if __name__ == "__main__":
    wait_for_services()
    app.run(host="0.0.0.0", port=5000, debug=True)
