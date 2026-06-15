from django import forms

from .models import Comment, Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post

        fields = (
            "content",
            "image",
        )

        widgets = {
            "content": forms.Textarea(
                attrs={
                    "class": "form-control composer-textarea",
                    "rows": 2,
                    "placeholder": "Share a thought...",
                }
            ),

            "image": forms.ClearableFileInput(
                attrs={
                    "class": "form-control form-control-sm",
                }
            ),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment

        fields = (
            "body",
        )

        widgets = {
            "body": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Write a comment...",
                }
            ),
        }
