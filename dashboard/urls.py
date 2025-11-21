from django.urls import path
from dashboard import views

urlpatterns = [
    path('',views.DisplayView),
    path('yourorders/', views.YourOrdersView, name='your_orders'),
    path('search/', views.SearchView, name='search'),
]