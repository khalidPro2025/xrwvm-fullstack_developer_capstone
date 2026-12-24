from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Review
class RegisterForm(UserCreationForm):
 first_name=forms.CharField(label='Prénom',max_length=150,required=True)
 last_name=forms.CharField(label='Nom',max_length=150,required=True)
 email=forms.EmailField(required=True)
 class Meta:
  model=User;fields=['username','first_name','last_name','email','password1','password2']
class ReviewForm(forms.ModelForm):
 purchase_date=forms.DateField(required=False,widget=forms.DateInput(attrs={'type':'date'}))
 class Meta:
  model=Review;fields=['text','purchase','purchase_date','car_model']
  labels={'text':'Votre avis','purchase':'Avez-vous acheté une voiture ?','purchase_date':"Date d'achat",'car_model':'Modèle de voiture'}
