from django.db import models

# Create your models here.

class BlogPost(models.Model):

    title = models.CharField(max_length=200)
    short_description = models.CharField(max_length=500)
    image = models.ImageField(upload_to='blog_images/', blank=True, null=True)
    def __str__(self):
        return self.title