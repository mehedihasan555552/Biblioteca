from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from datetime import timedelta
from django.utils import timezone
from django.urls import reverse

# Create your models here.

class Book(models.Model):
    title =models.CharField(max_length=255)
    author = models.CharField(max_length=255,null=True,blank=True)
    genre =models.CharField(max_length=255)
    isbn =models.CharField(max_length=255)
    created = models.DateField(auto_now_add=True)

   

    def __str__(self):
        return self.title
    

class Reserve(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)
    book = models.ForeignKey(Book,null=True,blank=True,on_delete = models.SET_NULL)
    created = models.DateField(auto_now_add=True)

    def __str__(self):
        return str(self.book)
    
    



class BannedUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    ban_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username




from django.utils import timezone
from datetime import datetime, timedelta
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Reserve, BannedUser

@receiver(post_save, sender=Reserve)
def check_ban_status(sender, instance, created, **kwargs):
    if created:
        reserve = instance
        user = reserve.user
        # Convert reserve.created to datetime if it's a date object
        reserve_created_datetime = timezone.make_aware(datetime.combine(reserve.created, datetime.min.time()))
        # Check if the reservation is older than 14 days
        if timezone.now() - reserve_created_datetime > timedelta(days=14):
            # Ban the user
            BannedUser.objects.create(user=user)

