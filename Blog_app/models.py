from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    category = models.CharField()
    

    def __str__(self):
        return self.category


class Blog(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()
    thumbnail_image = models.ImageField(upload_to='blog_thumbnails/',blank=True, null=True)
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title