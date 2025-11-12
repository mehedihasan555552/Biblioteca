from django.forms import ModelForm
from django.contrib.auth.forms import UserCreationForm
from .models import *
from django import forms
from django.contrib.auth.models import User


class CreateUserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','first_name','last_name', 'email', 'password1','password2']



class AddBooks(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title','author','genre','isbn']
        

class ReserveForm(forms.ModelForm):
    class Meta:
        model = Reserve
        fields = []