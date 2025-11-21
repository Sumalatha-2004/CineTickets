from django.shortcuts import render,redirect
from .models import Review
from django.contrib.auth.decorators import login_required
from accounts.models import User
from movies.models import Movie
from django.contrib import messages

# Create your views here.
@login_required
def Add_Review_View(request,slug):
    user = User.objects.get(username=request.user.username)
    if not Movie.objects.filter(slug=slug).exists():
        messages.error(request, "Invalid Request")
        return redirect('/')
    movie = Movie.objects.get(slug=slug)
    if request.method == "POST":
        rating = request.POST["rating"]
        review_text = request.POST["review_text"]
        Review.objects.create(user=user, movie=movie, rating=rating, review_text=review_text)
        messages.success(request, "Thank you for adding your feedback.")
        return redirect(f'/movies/movie_detail/{slug}/')
    return render(request, 'reviews/add_review.html')