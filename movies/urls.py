from django.urls import path
from movies import views

urlpatterns = [
    path('display/',views.Movies,name='display'),
    path('movie_detail/<slug>/',views.MovieView,name='movie_detail')
]