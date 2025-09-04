from django import forms
from django.core import validators
import re

class UserLoginForm(forms.Form):
    userName = forms.CharField()
    password = forms.CharField()
    
    def clean(self):
        user_data = super().clean()
        
        # username validate
        inpUser = user_data['userName']
        
        if not all(ch.isalpha() for ch in inpUser):
            raise forms.ValidationError('User name must be characters only')
        
        # password validate
        inpPass = user_data['password']
        pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9]).+$"
        
        if len(inpPass) < 8:
            raise forms.ValidationError('Password length must be at least 8 characters')
        elif not re.fullmatch(pattern, inpPass):
            raise forms.ValidationError('Password must be one cpital letter and one small letter and one digit')
        