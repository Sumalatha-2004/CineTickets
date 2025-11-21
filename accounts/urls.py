from django.urls import path
from . import views

urlpatterns = [
    path('register/',views.RegisterView,name='register'),
    path('login/',views.LoginView,name='login'),
    path('home/',views.HomeView,name='home'),
    path('logout/',views.LogoutView,name='logout'),
    path('identify/',views.IdentifyView,name='identify'),
    path('verifyotp/<en_uname>/',views.otpView,name='otp'),
    path('resendotp/<en_uname>/', views.ResendOTPView, name='resendotp'),
    path('resetpassword/<en_uname>/', views.ResetpasswordView, name='resetpassword')
]