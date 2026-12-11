from django import forms
from .models import Slist, Sitem


class SlistForm(forms.ModelForm):
    class Meta:
        model = Slist
        fields = ['title']


class SitemForm(forms.ModelForm):
    class Meta:
        model = Sitem
        fields = ['name', 'quantity', 'category']