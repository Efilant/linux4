from django.contrib import messages
from django.http import StreamingHttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ImageUploadForm
from .models import Image
from .storage import get_image_object, upload_image


def image_list(request):
    images = Image.objects.all()
    return render(request, "repository/image_list.html", {"images": images})


def image_upload(request):
    if request.method == "POST":
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = form.cleaned_data["image"]
            object_key = upload_image(uploaded_file)
            image = Image.objects.create(
                title=form.cleaned_data["title"],
                description=form.cleaned_data["description"],
                original_filename=uploaded_file.name,
                content_type=uploaded_file.content_type,
                size=uploaded_file.size,
                object_key=object_key,
            )
            messages.success(request, "Resim MinIO'ya yüklendi ve metadata PostgreSQL'e kaydedildi.")
            return redirect("image_detail", pk=image.pk)
    else:
        form = ImageUploadForm()

    return render(request, "repository/image_upload.html", {"form": form})


def image_detail(request, pk):
    image = get_object_or_404(Image, pk=pk)
    return render(request, "repository/image_detail.html", {"image": image})


def image_file(request, pk):
    image = get_object_or_404(Image, pk=pk)
    minio_response = get_image_object(image.object_key)

    def stream_file():
        try:
            yield from minio_response.stream(32 * 1024)
        finally:
            minio_response.close()
            minio_response.release_conn()

    response = StreamingHttpResponse(stream_file(), content_type=image.content_type)
    disposition = "attachment" if request.GET.get("download") == "1" else "inline"
    response["Content-Disposition"] = f'{disposition}; filename="{image.original_filename}"'
    return response
