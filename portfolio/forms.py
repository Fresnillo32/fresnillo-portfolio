from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "message"]
        widgets = {
            "name": forms.TextInput(
                attrs={"autocomplete": "name", "placeholder": "Your name"}
            ),
            "email": forms.EmailInput(
                attrs={"autocomplete": "email", "placeholder": "you@example.com"}
            ),
            "message": forms.Textarea(
                attrs={"placeholder": "Tell me a little about what’s on your mind.", "rows": 3}
            ),
        }
