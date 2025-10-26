from django.db import models
from django.contrib.auth import get_user_model

User=get_user_model()

class Hotel(models.Model):
    name=models.CharField(max_length=200)
    description=models.TextField()
    address=models.TextField()
    city=models.CharField(max_length=100)
    province=models.CharField(max_length=100)
    country=models.CharField(max_length=100)
    postal_code=models.CharField(max_length=20)
    phone=models.CharField(max_length=15)
    email=models.EmailField()
    website=models.URLField(blank=True) 
    start_rating=models.IntegerField(choices=[(i,i) for i in range(1,6)])
    manager=models.ForeignKey(User,on_delete=models.CASCADE)
    latitude=models.DecimalField(max_digits=9,decimal_places=6,null=True)
    longitude=models.DecimalField(max_digits=9,decimal_places=6,null=True)
    check_in_time=models.TimeField()
    check_out_time=models.TimeField()
    is_active=models.BooleanField(default=True)
    created_at=models.DateField(auto_now_add=True)
    updated_at=models.DateField(auto_now=True)  

class Amenity(models.Model):
    name=models.CharField(max_length=100,unique=True)
    icon=models.CharField(max_length=50,blank=True)

class HotelAmenity(models.Model):
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE)
    amenity=models.ForeignKey(Amenity,on_delete=models.CASCADE)

class HotelImage(models.Model):
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='hotel_images/')
    caption=models.CharField(max_length=200,blank=True)
    is_primary=models.BooleanField(default=False)

#Room Management 

class RoomType(models.Model):
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    description=models.TextField()
    max_occupancy=models.IntegerField()
    bed_type=models.CharField(max_length=50)
    room_size=models.DecimalField(max_digits=6,decimal_places=2)
    price_per_night=models.DecimalField(max_digits=10,decimal_places=2)

class Room(models.Model):
    ROOM_STATUS=[
        ('available','Available'),
        ('occupied','Occupied'),
        ('maintenance','Under Maintenance'),
        ('out_of_order','Out of Order')]
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE)
    RoomType=models.ForeignKey(RoomType,on_delete=models.CASCADE)
    room_number=models.CharField(max_length=10)
    floor=models.IntegerField
    status=models.CharField(max_length=20,choices=ROOM_STATUS,default='available')
        
class RoomAmenity(models.Model):
    room_type=models.ForeignKey(RoomType,on_delete=models.CASCADE)
    amenity=models.ForeignKey(Amenity,on_delete=models.CASCADE)
    
