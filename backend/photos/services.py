from io import BytesIO
from pathlib import Path

from django.core.files.base import ContentFile
from PIL import Image, ImageFilter


def generate_blurred_preview(photo, blur_radius=12):
    if not photo.image:
        return

    with Image.open(photo.image) as img:
        rgb_img = img.convert('RGB').filter(ImageFilter.GaussianBlur(radius=blur_radius))
        rgb_img.thumbnail((1400, 1400))

        temp_file = BytesIO()
        rgb_img.save(temp_file, format='JPEG', quality=80)
        temp_file.seek(0)

    original_name = Path(photo.image.name).stem
    preview_name = f'{original_name}_preview.jpg'
    photo.preview_image.save(preview_name, ContentFile(temp_file.read()), save=False)
