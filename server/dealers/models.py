from django.db import models
from django.contrib.auth.models import User
class CarMake(models.Model):
 name=models.CharField(max_length=100,unique=True)
 def __str__(self):return self.name
class CarModel(models.Model):
 make=models.ForeignKey(CarMake,on_delete=models.CASCADE,related_name='models')
 name=models.CharField(max_length=100)
 year=models.PositiveIntegerField()
 def __str__(self):return f'{self.make} {self.name} ({self.year})'
class Dealer(models.Model):
 name=models.CharField(max_length=160)
 state=models.CharField(max_length=80)
 city=models.CharField(max_length=100)
 address=models.CharField(max_length=200)
 def __str__(self):return self.name
class Review(models.Model):
 user=models.ForeignKey(User,on_delete=models.CASCADE)
 dealer=models.ForeignKey(Dealer,on_delete=models.CASCADE,related_name='reviews')
 text=models.TextField()
 purchase=models.BooleanField(default=False)
 purchase_date=models.DateField(null=True,blank=True)
 car_model=models.ForeignKey(CarModel,on_delete=models.SET_NULL,null=True,blank=True)
 created_at=models.DateTimeField(auto_now_add=True)
 class Meta:ordering=['-created_at']
