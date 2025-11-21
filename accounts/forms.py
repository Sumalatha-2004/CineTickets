from django import forms
from django.contrib.auth.forms import (UserCreationForm,AuthenticationForm)
from .models import User

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('first_name','last_name','username','email','phone','password1','password2')

class LoginForm(AuthenticationForm):
    class Meta:
        model = User
        fields = ('username','password')
        widgets = {
            'username': forms.TextInput(attrs={'placeholder':'Enter username'}),
            'password': forms.PasswordInput(attrs={'placeholder':'Enter password'})
        }

class IdentityForm(forms.Form):
    username = forms.CharField(label='Username', 
                               widget=forms.TextInput(attrs={'placeholder': 'Enter your username'}))
    
# class OTPForm(forms.Form):
#     otp = forms.CharField(max_length=4,label='Enter OTP',
#         widget=forms.TextInput(attrs={
#             'placeholder': '4-digit OTP',
#             'autocomplete': 'off'
#         })
#     )


class OTPForm(forms.Form):
    otp1 = forms.CharField(max_length=1,label='', required=True, widget=forms.TextInput(attrs={'class': 'otp-box', 'autocomplete': 'off'}))
    otp2 = forms.CharField(max_length=1,label='', required=True, widget=forms.TextInput(attrs={'class': 'otp-box', 'autocomplete': 'off'}))
    otp3 = forms.CharField(max_length=1,label='', required=True, widget=forms.TextInput(attrs={'class': 'otp-box', 'autocomplete': 'off'}))
    otp4 = forms.CharField(max_length=1,label='', required=True, widget=forms.TextInput(attrs={'class': 'otp-box', 'autocomplete': 'off'}))
