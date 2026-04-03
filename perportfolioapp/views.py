from django.shortcuts import render,redirect
from django.contrib import messages
from .models import *
from .forms import *

def home(request):
    return render(request,'home.html')

def base(request):
    return render(request,'base.html')

def about(request):
    return render(request,'about.html')

def projects(request):
    return render(request,'projects.html')

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Message sent successfully!")
            return redirect('contact')  
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})