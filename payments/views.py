from django.shortcuts import render,redirect
from bookings.models import Booking
from accounts.models import User
from django.conf import settings
import stripe
stripe.api_key = settings.STRIPE_SECRET_KEY
from payments.models import Payment
from django.core.mail import EmailMessage
from io import BytesIO
import qrcode
from django.contrib.auth.decorators import login_required
from bookings.models import BookingSeat
# Create your views here.

def Payment_View(request,booking_id):
    booking = Booking.objects.get(id=booking_id)
    if request.method == 'POST':
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data':{
                    'currency':'inr',
                    'product_data':{
                        'name':'Ticket Booking'
                    },
                    'unit_amount':int(booking.total_amount*100),
                },
                'quantity':1,
            }],
            mode='payment',
            billing_address_collection='required',
            success_url=f'http://127.0.0.1:8000/payments/success/{booking_id}/',
            cancel_url=f'http://127.0.0.1:8000/payments/failure/{booking_id}/')
        return redirect(session.url,code=303)
    return render(request,'payments/payment.html',{'STRIPE_PUBLIC_KEY':settings.STRIPE_PUBLIC_KEY,'booking':booking})

# def SuccessView(request,booking_id):
#     booking = Booking.objects.get(id=booking_id)
#     booking.status = 'Confirmed'
#     booking.save()
#     Payment.objects.create(
#         booking=booking,
#         amount = booking.total_amount,
#         payment_method = 'card',
#         status = 'Successful'
#     )
#     return render(request,'payments/success.html')



def SuccessView(request, booking_id):
    booking = Booking.objects.get(id=booking_id)
    booking.status = 'Confirmed'
    booking.save()

    Payment.objects.create(
        booking=booking,
        amount=booking.total_amount,
        payment_method='card',
        status='Successful'
    )

        # Generate QR Code with booking details
    booking_seats = BookingSeat.objects.filter(booking=booking)
    # Build seat info
    tickets = [
        f"{seat.seat.row_label.upper()}{seat.seat.seat_number} [{seat.seat.seat_type.capitalize()}]"
        for seat in BookingSeat.objects.filter(booking=booking)
    ]

    showtime = booking.showtime

    qr_data = (
        f"Booking ID: {booking.id}\n"
        f"User: {booking.user.get_full_name() or booking.user.username}\n"
        f"Movie: {showtime.movie.title}\n"
        f"Theater: {showtime.theater.name}, {showtime.theater.address}\n"
        f"Showtime: {showtime.showtime.strftime('%Y-%m-%d %I:%M %p')}\n"
        f"Seats: {', '.join(tickets)}\n"
        f"Total Amount: ₹{booking.total_amount}"
    )

    qr_image = qrcode.make(qr_data)
    buffer = BytesIO()
    qr_image.save(buffer, format='PNG')
    buffer.seek(0)

    email_body = (
        f"Hello {booking.user.get_full_name() or booking.user.username},\n\n"
        f"Your booking for {showtime.movie.title} at {showtime.theater.name} is confirmed.\n"
        f"Showtime: {showtime.showtime.strftime('%Y-%m-%d %I:%M %p')}\n"
        f"Seats: {', '.join(tickets)}\n"
        f"Total Amount: ₹{booking.total_amount}\n\n"
        f"Thank you for booking with us!"
    )

    email = EmailMessage(
        subject='🎟️ Booking Confirmation',
        body=email_body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[booking.user.email],
    )
    email.attach(f'booking_{booking.id}.png', buffer.read(), 'image/png')
    email.send(fail_silently=False)



    return render(request, 'payments/success.html')



def FailureView(request,booking_id):
    booking = Booking.objects.get(id=booking_id)
    booking.status = 'cancelled'
    booking.save()
    Payment.objects.create(
        booking=booking,
        amount = booking.total_amount,
        payment_method = 'card',
        status = 'Failed'
    )
    return render(request,'payments/failure.html')
