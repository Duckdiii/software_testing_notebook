MAX_HOURS = 6

def can_book(role, hours, room_available, approved):
    if hours <= MAX_HOURS and room_available:
        return True
    return False

def booking_label(room_name):
    return "Booking: " + room_name
