from django.contrib import messages
from django.contrib.auth import login, logout
from django.shortcuts import redirect, render
import torch

from .forms import RegistrationForm, LoginForm

model = None


def load_model():
    global model
    if model is None:
        model = torch.hub.load("FIREFIGHTERAI/yolov5", "custom",
                               path="models/best.pt", source="local")

def home_page(request):
    return render(request,'fire/home/Home.html')
# Create your models here.


def about_page(request):
    return render(request,'fire/about.html')


def user_registration(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Account created for {user.username}')
            return redirect('home')
        else:
            messages.error(request, 'Please fill all the fields correctly')
            # If form is invalid, render the form with error messages
            return render(request, 'fire/register.html', {'form': form})
    else:
        form = RegistrationForm()
        # For GET requests, render the empty form
        return render(request, 'fire/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()

            login(request, user)


            messages.success(request, f'Login successful for {user.username}')
            return redirect('home')
        else:
            messages.error(request, 'Please fill all the fields correctly')
            return render(request, 'fire/login.html', {'form': form})
    else:
        form = LoginForm()
        return render(request, 'fire/login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.warning(request, f'You have been logged out')
    return redirect('login')


def api(request):
    return render(request, 'fire/api.html')
