from django.conf import settings
from django.db import models

from photos.models import Photo


class Like(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='likes', on_delete=models.CASCADE)
    photo = models.ForeignKey(Photo, related_name='likes', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'photo')
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new:
            Photo.objects.filter(pk=self.photo_id).update(likes_count=models.F('likes_count') + 1)

    def delete(self, *args, **kwargs):
        photo_id = self.photo_id
        super().delete(*args, **kwargs)
        Photo.objects.filter(pk=photo_id, likes_count__gt=0).update(likes_count=models.F('likes_count') - 1)

    def __str__(self):
        return f'{self.user} liked {self.photo}'
