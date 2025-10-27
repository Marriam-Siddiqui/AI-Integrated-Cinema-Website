# api/urls.py
from django.urls import path
from .views import get_movies, chat

urlpatterns = [
    path('movies/', get_movies, name='get_movies'),
    path('chat/', chat, name='chat'),
]