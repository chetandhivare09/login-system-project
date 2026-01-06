from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from accounts.models import StudentProfile


@login_required
def home(request: HttpRequest) -> HttpResponse:
    user = request.user
    role = "admin" if user.is_staff or user.is_superuser else "student"

    profile = None
    if role == "student":
        profile = StudentProfile.objects.filter(user=user).first()

    return render(
        request,
        "dashboard/home.html",
        {
            "role": role,
            "profile": profile,
        },
    )
