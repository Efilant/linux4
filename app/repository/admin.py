from django.contrib import admin

from .models import Image


@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ("title", "original_filename", "content_type", "size", "uploaded_at")
    search_fields = ("title", "original_filename", "object_key")
