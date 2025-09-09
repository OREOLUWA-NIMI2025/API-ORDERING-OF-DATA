from django.contrib import admin
from .models import Music,Genre

admin.site.register([Music, Genre])