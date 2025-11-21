from django.urls import path
from payments import views

urlpatterns = [
    path('pay/<int:booking_id>/',views.Payment_View,name='payment'),
    path('success/<int:booking_id>/',views.SuccessView,name='success'),
    path('failure/<int:booking_id>/',views.FailureView,name='failure')
]