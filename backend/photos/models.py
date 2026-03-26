from decimal import Decimal

from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Photo(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    image = models.ImageField(upload_to='originals/')
    preview_image = models.ImageField(upload_to='previews/', blank=True, null=True)
    category = models.ForeignKey(Category, related_name='photos', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    likes_count = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['-created_at']


    def save(self, *args, **kwargs):
        should_generate_preview = not self.preview_image and bool(self.image)
        super().save(*args, **kwargs)
        if should_generate_preview:
            from .services import generate_blurred_preview

            generate_blurred_preview(self)
            super().save(update_fields=['preview_image'])

    def __str__(self):
        return self.title
