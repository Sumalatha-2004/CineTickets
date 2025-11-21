from django.shortcuts import render,redirect
from movies.models import Movie, Cast
from django.contrib.auth.decorators import login_required
from bookings.models import Booking

def DisplayView(request):
    movies = Movie.objects.all()
    context = {
        'movies': movies
    }
    return render(request, 'dashboard/home.html', context)

@login_required
def YourOrdersView(request):
    user = request.user
    bookings_qs = Booking.objects.filter(user=user)
    context={
        'bookings': bookings_qs
    }
    return render(request,'dashboard/orders.html',context)

def SearchView(request):
    if request.method == 'POST':
        search_query = request.POST.get('search_query', '')
        print("🔍 Search query received:", search_query)  # DEBUG: Should print in terminal
        movies = Movie.objects.filter(title__icontains=search_query)
        return render(request, 'dashboard/search.html', {
            'movies': movies,
            'search_query': search_query
        })
    return render(request, 'dashboard/search.html')

