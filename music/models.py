from django.db import models
from django_extensions.db.fields import AutoSlugField

# Create your models here.
class Genre(models.Model):
    name = models.CharField(max_length=250)
    slug = AutoSlugField(populate_from=['name'])
    description = models.TextField()

    def __str__(self):
        return self.name
    
    class Meta:
       verbose_name_plural = "Genre"



class Music(models.Model):
    title = models.CharField(max_length=250)
    slug = AutoSlugField(populate_from=['title'])
    description = models.TextField()
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    duration = models.CharField(max_length=100)
    cover_image = models.ImageField(upload_to='Artist_images')

    def __str__(self):
     return self.title
    
    class Meta:
       verbose_name_plural = "Music"