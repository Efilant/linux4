from django import forms


class ImageUploadForm(forms.Form):
    title = forms.CharField(
        label="Başlık",
        max_length=120,
        widget=forms.TextInput(attrs={"placeholder": "Resim başlığı"}),
    )
    description = forms.CharField(
        label="Açıklama",
        required=False,
        widget=forms.Textarea(attrs={"rows": 4, "placeholder": "Resim açıklaması"}),
    )
    image = forms.FileField(
        label="Resim Dosyası",
        widget=forms.ClearableFileInput(attrs={"accept": "image/*"}),
    )

    def clean_image(self):
        image = self.cleaned_data["image"]
        content_type = getattr(image, "content_type", "")

        if not content_type.startswith("image/"):
            raise forms.ValidationError("Lütfen yalnızca resim dosyası yükleyin.")

        return image
