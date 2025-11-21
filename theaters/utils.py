from theaters.models import Seat, Theater

def create_seats(theater, seat_type, rows=5, seats_per_row=10):

    import string
    alphabet = list(string.ascii_uppercase)

    for i in range(rows):
        row_label = alphabet[i]
        for seat_num in range(1, seats_per_row + 1):
            Seat.objects.create(
                theater=theater,
                row_label=row_label,
                seat_number=seat_num,
                seat_type=seat_type
            )
            