from django.contrib import messages
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.utils import timezone

from .forms import ContactForm


def home(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request, "Thank you — your message has been received. I’ll be in touch soon."
            )
            return HttpResponseRedirect(f"{reverse('home')}#contact")
    else:
        form = ContactForm()

    return render(
        request,
        "portfolio/home.html",
        {"form": form, "current_year": timezone.localdate().year},
    )
