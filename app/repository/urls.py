from django.urls import path

from . import views


urlpatterns = [
    path("", views.image_list, name="image_list"),
    path("upload/", views.image_upload, name="image_upload"),
    path("images/<int:pk>/", views.image_detail, name="image_detail"),
    path("images/<int:pk>/file/", views.image_file, name="image_file"),
]
