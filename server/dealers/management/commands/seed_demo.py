from django.core.management.base import BaseCommand
from dealers.models import Dealer,CarMake,CarModel
class Command(BaseCommand):
 help='Ajoute des données de démonstration fictives'
 def handle(self,*args,**kwargs):
  for name,state,city,address in [('Prairie Auto Center','Kansas','Wichita','120 Main Street'),('Sunset Motors','California','San Diego','400 Coast Road'),('Capitol Cars','Texas','Austin','80 Oak Avenue'),('Heartland Auto','Kansas','Topeka','25 Elm Street')]:
   Dealer.objects.get_or_create(name=name,defaults={'state':state,'city':city,'address':address})
  for make,model,year in [('Audi','A6',2010),('Toyota','Corolla',2020),('Ford','Focus',2018)]:
   obj,_=CarMake.objects.get_or_create(name=make);CarModel.objects.get_or_create(make=obj,name=model,year=year)
  self.stdout.write(self.style.SUCCESS('Données fictives ajoutées.'))
