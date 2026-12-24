from django.db import models
from django.contrib.auth.models import User
import os

def user_directory_path(instance, filename):
    # Файлы будут загружаться в MEDIA_ROOT/uploads/user_<id>/<filename>
    return 'uploads/user_{0}/{1}'.format(instance.user.id, filename)

class ImageUpload(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    original_image = models.ImageField(upload_to=user_directory_path)
    processed_image = models.ImageField(upload_to='results/', null=True, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)