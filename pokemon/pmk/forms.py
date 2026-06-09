from django import forms
from .models import register
class Registerform(forms.ModelForm):
    email=forms.EmailField(widget=forms.EmailInput(attrs={"placeholder":"Email"}))
    password=forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder":"Password"}),
        label="Password",
    )
    class Meta:
        model=register
        fields=["name","email","age","password"]
        widgets={
            "name":forms.TextInput(attrs={"placeholder":"Name"}),
            "age":forms.NumberInput(attrs={"placeholder":"Age"}),
        }
        labels={
            "name":"Name",
            "age":"Age",
            "email":"Email",
            "password":"Password",
        }
class Loginform(forms.Form):
    email=forms.EmailField(widget=forms.EmailInput(attrs={"placeholder":"Email"}))
    password=forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder":"Password"}),
        label="Password",
    )
