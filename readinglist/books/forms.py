from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'status', 'rating']  
        widgets = {
            'status': forms.Select(attrs={'onchange': "toggleRatingField()"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.status != 'FIN':
            self.fields['rating'].widget = forms.HiddenInput()