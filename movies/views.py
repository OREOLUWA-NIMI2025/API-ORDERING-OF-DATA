from django.shortcuts import render, get_object_or_404
from rest_framework import status
from .serializers import MovieCreateSerializer, MovieGenreSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Movies, Genre




class CreateMoviesAPIViews(APIView):
    def post(self, request):
        create_movies =MovieCreateSerializer(data=request.data)
        if create_movies.is_valid(raise_exception=True):
           create_movies.save()
           return Response(create_movies.data, status=status.HTTP_201_CREATED)


class ListSingleMoviesAPIViews(APIView):
    def get(self, request, slug):
        get_movies = get_object_or_404(Movies,slug=slug)
        serializer = MovieGenreSerializer(get_movies)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

class CreatMoviesAPIViews(APIView):
    def post(self, request):
        create_movies = MovieCreateSerializer(data=request.data)
        if create_movies.is_valid(raise_exception=True):
            create_movies.save()
            return Response(create_movies.data, status=status.HTTP_201_CREATED)


class ListAllMoviesAPIView(APIView):
    def get(self, reqeust):
        list_all = Movies.objects.all()
        serializer = MovieCreateSerializer(list_all, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class UpdateMoviesAPIView(APIView):
    def put(self, request, slug):
        update_movies = get_object_or_404(Movies, slug=slug)
        serializer = MovieCreateSerializer(update_movies, data=request.data, partial=True)
        if serializer.is_valid():
           serializer.save()
        return Response(serializer.data,status=status.HTTP_200_OK )


class DeleteMoviesAPIViews(APIView):
    def delete(self, request, slug):
        delete_movies = get_object_or_404(Movies, slug=slug)
        delete_movies.delete()
        return Response("Movie has been delete succesfully", status=status.HTTP_204_NO_CONTENT)


class CreateMovieGenreAPIView(APIView):
    def post(self, reqeust):
        create_genre = MovieGenreSerializer(data=reqeust.data)
        if create_genre.is_valid(raise_exception=True):
            create_genre.save()
        return Response(create_genre.data, status=status.HTTP_201_CREATED)


class ListSingleMoviesgenre(APIView):
    def get(self, request, slug):
        single_genre = get_object_or_404(Genre, slug=slug)
        serializer= MovieGenreSerializer(single_genre)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ListMovieGenreAPIView(APIView):
    def get(self, request):
        list_genre = Genre.objects.all()
        serializer = MovieGenreSerializer(list_genre, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class UpdateMoviesGenreAPIView(APIView):
    def put(self, request, slug):
        update_genre = get_object_or_404(Genre, slug=slug)
        serializer = MovieGenreSerializer(update_genre, data=request.data,partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)


class DeleteMoviesGenreAPIView(APIView):
    def delete(self, reqeust, slug):
        delete_genre = get_object_or_404(Genre, slug=slug)
        delete_genre.delete()
        return Response("genre has been delete succesfully", status=status.HTTP_204_NO_CONTENT) 