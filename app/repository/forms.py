from django import forms


class ImageUploadForm(forms.Form):
    title = forms.CharField(label="Başlık", max_length=120)
    description = forms.CharField(label="Açıklama", required=False, widget=forms.Textarea(attrs={"rows": 3}))
    image = forms.FileField(label="Resim dosyası")

    def clean_image(self):
        image = self.cleaned_data["image"]
        content_type = getattr(image, "content_type", "")

        if not content_type.startswith("image/"):
            raise forms.ValidationError("Lütfen yalnızca resim dosyası yükleyin.")

        return image
