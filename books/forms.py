 
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Book, Review

 
 
class SignUpForm(UserCreationForm):
 
    email = forms.EmailField(required=True)
 
    class Meta:
        model = User
        fields = ('username', 'email')
 

class BookForm(forms.ModelForm):
 
    class Meta:
        model = Book
 
        fields = [
            'title',
            'author',
            'notes',
            'status',
        ]
 
        widgets = {
            'notes': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Add your notes about this book...'
            }),
        }
    def clean_title(self):
        title = self.cleaned_data.get('title', '')
    
        title = title.strip()
    
        if not title:
            raise forms.ValidationError(
                "Book title cannot be empty."
            )
    
        if len(title) < 2:
            raise forms.ValidationError(
                "Book title must contain at least 2 characters."
            )
    
        return title
    
    
    def clean_author(self):
        author = self.cleaned_data.get('author', '')
    
        author = author.strip()
    
        if not author:
            raise forms.ValidationError(
                "Author name cannot be empty."
            )
    
        return author
 

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'review_text']
        widgets = {
            'rating': forms.Select(),
            'review_text': forms.Textarea(attrs={
                'rows': 5,
                'placeholder': 'Write your thoughts about this book...'
            }),
        }
    def clean_review_text(self):
        review_text = self.cleaned_data.get('review_text', '')
    
        review_text = review_text.strip()
    
        if not review_text:
            raise forms.ValidationError(
                "Please write something about the book."
            )
    
        if len(review_text) < 5:
            raise forms.ValidationError(
                "Your review must contain at least 5 characters."
            )
    
        return review_text
    