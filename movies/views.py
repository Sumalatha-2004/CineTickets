from django.shortcuts import render
from .models import Movie,Cast
from reviews.models import Review
from django.db.models import Avg, Count, Sum
from datetime import datetime,timedelta


# Create your views here.
def Movies(request):
    movies = Movie.objects.all()
    context = {
        'movies': movies
    }
    return render(request, 'movies/movies.html', context)


def MovieView(request,slug):
    movie = Movie.objects.get(slug=slug)
    casts = Cast.objects.filter(movie=movie)
    reviews = Review.objects.filter(movie=movie)
    rating = reviews.aggregate(avg = Avg('rating'))['avg'] 
    if rating is None:
        rating = 0  # Default value if no reviews exist 
    elif (rating - int(rating)) > 0:
        rating = '{:.1f}'.format(rating)
    else:    
        rating = int(rating)

    today = datetime.today().date()
    dates = [today + timedelta(days=i) for i in range(7)]

    context = {
        'movie': movie,
        'casts': casts,
        'reviews': reviews,
        'rating': rating,
        'today': today,
        'dates': dates
    }
    return render(request, 'movies/movie.html', context)