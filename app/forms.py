from app.models import *
from django import forms

class UserMF(forms.ModelForm):
    class Meta:
        model=User
        fields={'username','password','email'}
        help_texts={'username':'','password':'it will be hidden'}
        widgets={'password':forms.PasswordInput}
        

class profileMF(forms.ModelForm):
    class Meta:
        model=profile
        #fields='__all__'
        exclude=['username']
        

