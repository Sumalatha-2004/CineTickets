from django.shortcuts import render,redirect
from theaters.models import Theater,Showtime,Seat
from django.core.mail import send_mail
from accounts.models import User
from movies.models import Movie
from django.http import HttpResponse
from datetime import datetime,timedelta
from django.contrib.auth.decorators import login_required
import json
from bookings.models import Booking,BookingSeat
from django.conf import settings
from django.contrib import messages
import qrcode
from io import BytesIO
from django.core.mail import EmailMessage
# Create your views here.


def Theater_Showtime_View(request,slug,date_str):
    if not Movie.objects.filter(slug=slug).exists():
        return HttpResponse('Invalid Request')
    movie = Movie.objects.get(slug=slug)
    selected_date = datetime.strptime(date_str,'%Y-%m-%d').date()
    if selected_date == datetime.now().date():
        theater_showtimes = [Showtime.objects.filter(movie=movie,showtime__date = selected_date,showtime__time__gt=datetime.now().time(),
                                theater=theater).order_by('showtime')
                          for theater in Theater.objects.all()
                    if Showtime.objects.filter(movie=movie,showtime__date = selected_date,showtime__time__gt=datetime.now().time(),
                                theater=theater).exists()]
    else:
        theater_showtimes = [Showtime.objects.filter(movie=movie,showtime__date = selected_date,
                                theater=theater).order_by('showtime')
                          for theater in Theater.objects.all()
                    if Showtime.objects.filter(movie=movie,showtime__date = selected_date,
                                theater=theater).exists()]
    
    today = datetime.today().date()
    dates = [today + timedelta(days=i) for i in range(7)]
    context ={
        'movie': movie,
        'theater_showtimes': theater_showtimes,
        'today' : today,
        'dates' : dates,
        'selected_date': selected_date,
    }
    return render(request,'theaters/showtimes.html',context)

def seat_selection_view(request, show_id):
    showtime = Showtime.objects.get(id=show_id)
    theater = showtime.theater
    movie = showtime.movie
    seats = Seat.objects.filter(theater=theater).order_by('-row_label', 'seat_number')

    seat_rows = {}
    booked_seats = [BookingSeat.seat for BookingSeat in BookingSeat.objects.filter(showtime=showtime)]
    for seat in seats:
        row = (seat.row_label,seat.seat_type)
        if row not in seat_rows:
            seat_rows[row] = []
        if seat not in booked_seats:
            seat_rows[row].append(seat)
        else:
            seat_rows[row].append(0)

    context = {
        'movie' : movie,
        'theater' : theater,
        'seats' : seats,
        'showtime' : showtime,
        'seat_rows' : seat_rows
    }    

    return render(request, 'theaters/seat_selection.html', context)

@login_required
def BookTicketView(request,show_id):
    if request.method == 'POST':
        selected_seats = json.loads(request.POST['selected_seats'])
        total_amount = eval(request.POST['total_amount'])
        tickets = []
        user = User.objects.get(username = request.user.username)
        showtime = Showtime.objects.get(id=show_id)
        convenience_fee = total_amount *0.1
        sub_total = total_amount + convenience_fee
        booking = Booking.objects.create(user=user,
                                        showtime=showtime,
                                        total_amount=sub_total)


        for seat in selected_seats:
            id = seat['id'] 
            seat_obj = Seat.objects.get(id=id)
            # Compose seat info as "RowNumber (Type)", e.g., "A1 (recliner)"
            tickets.append(f"{seat_obj.row_label}{seat_obj.seat_number} ({seat_obj.seat_type})")
            BookingSeat.objects.create(
                booking=booking, 
                seat=seat_obj,
                showtime=showtime
            )

        context={
            'tickets':tickets,
            'convenience_fee':convenience_fee,
            'sub_total':sub_total,
            'total_amount':total_amount,
            'showtime':showtime,
            'booking':booking,
            'STRIPE_PUBLIC_KEY': settings.STRIPE_PUBLIC_KEY
        }
        return render(request,'bookings/proceed_to_payment.html',context)
    return HttpResponse('Invalid Request')



@login_required
def cancel_ticket(request,booking_id):
    if request.method == "POST":
        booking = Booking.objects.get(id=booking_id)
        booking.status="cancelled"
        booking.save()
        qs = BookingSeat.objects.filter(booking=booking)
        booking.delete()
        send_mail(
            'Booking Cancellation',
            f'Your booking for {booking.showtime.movie.title} at {booking.showtime.theater.name} on {booking.showtime.showtime.strftime('%Y-%m-%d %I:%M %p')} has been cancelled and your money has been refunded to your account.',
            'sumayadav2406@gmail.com',
            [request.user.email],
            fail_silently=False,
        )
        messages.success(request,'Ticket Cancelled')
    return redirect('your_orders')


