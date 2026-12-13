from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import RegistrationForm, LoginForm
from .models import User
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.hashers import check_password

def home(request):
    return render(request, 'home.html')

def overview(request):
    return render(request, 'overview.html')

def vote(request):
    return render(request, 'vote.html')


def about(request):
    return render(request, 'about.html')

def candetail(request):
    return render(request, 'candetail.html')

def feedback(request):
    return render(request, 'feedback.html')


# Registration View
def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            # Save user with hashed password
            User.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                password=make_password(form.cleaned_data['password'])
            )
            messages.success(request, 'Registration successful. Please login.')
            return redirect('login_view')
    else:
        form = RegistrationForm()

    return render(request, 'register.html', {'form': form})

# Login View

def login_view(request):
    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        email = form.cleaned_data['email']
        word = form.cleaned_data['word']

        user = User.objects.filter(email=email).first()

        if user is None:
            form.add_error(None, 'Invalid email or password')
        else:
            if check_password(word, user.password):
                messages.success(request, f'Welcome back, {user.name}!')
                return redirect('home')
            else:
                form.add_error(None, 'Invalid email or password')

    return render(request, 'votersapp/login_view.html', {'form': form})

