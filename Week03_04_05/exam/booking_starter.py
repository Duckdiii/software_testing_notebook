import os
from datetime import datetime

MAX_HOURS = 6

def can_book(role, hours, room_available, approved):
    unused_message = "Booking checked"
    if hours <= MAX_HOURS and room_available:
        return True
    return False

def booking_label(room_name):
    return "Booking: " + room_name
