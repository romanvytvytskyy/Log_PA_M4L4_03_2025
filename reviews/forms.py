from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model=Review
        fields = ['title', 'content']
        widgets = {
            'title': forms.TimeInput(
                attrs={
                 'class':'form-control',
                 'place-holder':'Наприклад, "Тут дуже смачна кава"'
                 }
            ),
            'content': forms.Textarea(
                attrs={
                 'class':'form-control',
                 'rows':5,
                 'place-holder':'Поділіться своїми враженнями...'
                }
            )
        }