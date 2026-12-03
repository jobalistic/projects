from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth.models import User
from project.models import BankAccount

class UserRegistry(UserCreationForm):
    email = forms.EmailField()
    class Meta:
        model = User
        fields = ["username","first_name","last_name","email","password1","password"]

class BankAccountForm(forms.ModelForm):
    class Meta:
        model = BankAccount
        fields = ["phone","address","picture"]
    
class LoginForm(AuthenticationForm):
    username = forms.CharField(max_length = 128)
    password = forms.CharField(widget = forms.PasswordInput(),max_length = 128)
