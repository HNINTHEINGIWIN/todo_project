from django import forms
from .models import Article

class ArticleForm(forms.ModelForm):
    event_date = forms.DateField(required=False, widget=forms.DateInput(attrs={'type':'date'}))
    class Meta:
        model = Article
        fields = ['title','content','is_event','event_date']
