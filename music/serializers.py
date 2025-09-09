from rest_framework import serializers
from .models import Genre, Music

class MusicCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Music
        fields = ['title']

class MusicGenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['name']