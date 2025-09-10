from django import forms
from .models import Category


class BlogForm(forms.Form):
    category = forms.ModelChoiceField(queryset=Category.objects.all())
    title = forms.CharField(max_length=200)
    content = forms.CharField(widget=forms.Textarea)
    thumbnail_image = forms.ImageField(required=False)
