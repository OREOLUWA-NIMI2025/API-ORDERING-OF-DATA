from rest_framework import serializers
from .models import Movies, Genre
class MovieCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movies
        fields = "__all__"


class MovieGenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = "__all__"