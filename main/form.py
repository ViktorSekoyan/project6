from django import forms
from .models import Indexform

class Indexformform(forms.ModelForm):
    class Meta:
        model = Indexform
        fields = ['name','email','subject','message']