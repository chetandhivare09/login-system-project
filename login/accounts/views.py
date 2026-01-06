from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import LoginForm, SignUpForm
from .models import StudentProfile


def login_view(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return redirect("dashboard:home")

    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            identifier = form.cleaned_data["identifier"].strip()
            password = form.cleaned_data["password"]

            username = identifier
            if "@" in identifier:
                user = User.objects.filter(email__iexact=identifier).first()
                if user:
                    username = user.username

            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, "Login successful.")
                return redirect("dashboard:home")

            messages.error(request, "Invalid username/email or password.")
    else:
        form = LoginForm()

    return render(request, "accounts/login.html", {"form": form})


def signup_view(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return redirect("dashboard:home")

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user: User = form.save(commit=False)
            user.email = form.cleaned_data["email"].strip().lower()
            user.set_password(form.cleaned_data["password1"])
            user.save()

            # Role-based users:
            # - admin: handled via Django admin (is_staff / is_superuser)
            # - student: default for signups
            StudentProfile.objects.get_or_create(user=user)

            messages.success(request, "Account created successfully. You can now log in.")
            return redirect("accounts:login")
    else:
        form = SignUpForm()

    return render(request, "accounts/signup.html", {"form": form})


@login_required
def logout_view(request: HttpRequest) -> HttpResponse:
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("accounts:login")
