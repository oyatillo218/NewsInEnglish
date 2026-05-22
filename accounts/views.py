from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.models import User

# Create your views here.
def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username", "")
        password = request.POST.get("password", "")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            auth_login(request, user)
            return redirect("/")

        return render(
            request,
            "login.html",
            {"error": "Invalid username or password"}
        )

    return render(request, "login.html")




def register_view(request):

    if request.method == "POST":

        username = request.POST.get("username", "")
        email = request.POST.get("email", "")
        password = request.POST.get("password", "")

        # username oldin mavjudmi
        if User.objects.filter(username=username).exists():

            return render(
                request,
                "register.html",
                {"error": "Username already exists"}
            )

        # user yaratish
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # avtomatik login qilish
        auth_login(request, user)

        return redirect("/")

    return render(request, "register.html")