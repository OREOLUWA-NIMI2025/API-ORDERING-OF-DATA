from django.urls import path
from .views import ListSingleMoviesAPIViews, ListAllMoviesAPIView, UpdateMoviesAPIView, DeleteMoviesAPIViews, CreateMovieGenreAPIView, UpdateMoviesGenreAPIView, DeleteMoviesGenreAPIView, CreateMoviesAPIViews, ListSingleMoviesgenre,ListMovieGenreAPIView
urlpatterns = [
    path('<slug:slug>/single/',ListSingleMoviesAPIViews.as_view(), name='single-movies'),
    path('all/', ListAllMoviesAPIView.as_view(), name='list-all-movies'),
    path('<slug:slug>/movieupdate/', UpdateMoviesAPIView.as_view(), name='update-movies'),
    path('<slug:slug>/delete/',DeleteMoviesAPIViews.as_view(), name='delete-movies'),
    path('create/', CreateMoviesAPIViews.as_view(), name='create-moveies'),

    #These is for the genre now everthing works on testing
    path('list/genre/',ListMovieGenreAPIView.as_view(), name='list-movie-genre'),
    path('create/genre/', CreateMovieGenreAPIView.as_view(), name='create-movie-genre'),
    path('<slug:slug>/genreupdate/', UpdateMoviesGenreAPIView.as_view(), name='upate-movie-genre'),
    path('<slug:slug>/delete/genre/', DeleteMoviesGenreAPIView.as_view(), name='delete-movie-genre'),
    path('<slug:slug>/single/genre/', ListSingleMoviesgenre.as_view(), name='single-genre')
]