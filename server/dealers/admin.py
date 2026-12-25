from django.contrib import admin
from .models import CarMake,CarModel,Dealer,Review
admin.site.register([CarMake,CarModel,Dealer,Review])
