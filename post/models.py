from django.db import models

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

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Post'
        verbose_name_plural = 'Posts'
        db_table = 'post'

