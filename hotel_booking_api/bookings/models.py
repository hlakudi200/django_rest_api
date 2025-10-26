from django.db import models
from django.contrib.auth import get_user_model
from hotels.models import Hotel,Room 

User=get_user_model()

class Booking(models.Model):
   BOOKING_STATUS = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('checked_in', 'Checked In'),
        ('checked_out', 'Checked Out'),
        ('cancelled', 'Cancelled'),
        ('no_show', 'No Show'),
    ]
   
   user=models.ForeignKey(User,on_delete=models.CASCADE)
   hotel=models.ForeignKey(Room,on_delete=models.CASCADE)
   check_in_date=models.DateField()
   check_out_date=models.DateField()
   adults=models.IntegerField()
   children=models.IntegerField(default=0)
   total_price=models.DecimalField(max_digits=10,decimal_places=2)
   status=models.CharField(max_length=20,choices=BOOKING_STATUS,default='pending')
   special_request=models.TextField(blank=True)
   bookin_reference=models.CharField(max_length=20,unique=True)
   created_at=models.DateTimeField(auto_now_add=True)
   updated_at=models.DateTimeField(auto_now=True)
   
class BookingGuest(models.Model):
    booking=models.ForeignKey(Booking,on_delete=models.CASCADE)
    first_name=models.CharField(max_length=50)
    last_name=models.CharField(max_length=50)
    email=models.EmailField()
    phone=models.CharField(max_length=15)
    date_of_birth=models.DateField()
   