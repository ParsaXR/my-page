from django import forms
from .models import Comment

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["user_name", "text", "rating"]
        labels = {
            "user_name": "Your Name",
            "text": "Your Comment",
            "rating": "Rate This Post (1-5)"
        }
