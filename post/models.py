from django.db import models
from django.core.files.base import ContentFile
from io import BytesIO
from PIL import Image

class Category(models.Model):
    name = models.CharField(max_length = 100)

    created_at = models.DateTimeField(auto_now_add = True, blank = True, null = True)
    updated_at = models.DateTimeField(auto_now = True, blank = True, null = True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        db_table = 'category'

class Post(models.Model):
    category = models.ForeignKey(Category, on_delete = models.CASCADE, related_name='posts')
    title = models.CharField(max_length = 100)
    description = models.TextField()
    image = models.ImageField(upload_to = 'post/images/')

    created_at = models.DateTimeField(auto_now_add = True, blank = True, null = True)
    updated_at = models.DateTimeField(auto_now = True, blank = True, null = True)

    def save(self, *args, **kwargs):
        if self.image:
            img = Image.open(self.image)
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
            buffer = BytesIO()
            img.save(buffer, "WEBP", quality=85)
            buffer.seek(0)
            file_name = self.image.name.split('.')[0] + ".webp"
            self.image.delete(save=False)
            self.image = ContentFile(buffer.read(), name=file_name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Post'
        verbose_name_plural = 'Posts'
        db_table = 'post'

