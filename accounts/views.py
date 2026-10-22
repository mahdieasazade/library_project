from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegisterForm
from django.contrib import messages
from django.contrib.auth.views import LoginView


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return render(request, "accounts/register.html", {
                "form": RegisterForm(),
                "success": "ثبت‌نام با موفقیت انجام شد.",
                "redirect_home": True,
            })
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})


class CustomLoginView(LoginView):
    template_name = "accounts/login.html"

    def form_valid(self, form):
        login(self.request, form.get_user())

        return render(
            self.request,
            self.template_name,
            {
                "form": form,
                "success": "با موفقیت وارد حساب شدید.",
                "redirect_home": True,
            },
        )