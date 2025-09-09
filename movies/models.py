from django.db import models
from django_extensions.db.fields import AutoSlugField

class Genre(models.Model):
    name = models.CharField(max_length=250)
    slug = AutoSlugField(populate_from=['name'])
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
    
    class Meta:
       verbose_name_plural = "Genre"



class Movies(models.Model):
    title = models.CharField(max_length=250)
    slug = AutoSlugField(populate_from=['title'])
    description = models.TextField()
    Genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    duration = models.CharField(max_length=100)
    poster = models.ImageField(upload_to="movie_image")
    trailer = models.FileField(upload_to="movie_trailer")
    download_urls = models.URLField(blank=True, null=True)


    def __str__(self):
     return self.title
    
    class Meta:
       verbose_name_plural = "Movies"


