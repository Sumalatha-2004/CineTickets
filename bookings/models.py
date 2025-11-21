from django.db import models

# Create your models here.

from accounts.models import User
from theaters.models import Showtime, Seat

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    showtime = models.ForeignKey(Showtime, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    booking_time = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending',
                               choices=[['Pending', 'Pending'],
                                        ['Confirmed', 'Confirmed'],
                                        ['Cancelled', 'Cancelled']])

class BookingSeat(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE)
    showtime = models.ForeignKey(Showtime,on_delete=models.SET_NULL,null=True,blank=True)