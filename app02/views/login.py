from django import forms
from django.http import HttpRequest
from django.shortcuts import redirect, render
from requests import session

from app02 import models


class LoginForm(forms.Form):
    username = forms.CharField(
        label="Username",
        max_length=100,
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Please input username"}
        ),
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(
            attrs={"class": "form-control", "placeholder": "please input password"}
        ),
    )


def login(request: HttpRequest):
    if request.method == "GET":
        form = LoginForm()
        return render(request, "login.html", {"form": form})

    form = LoginForm(data=request.POST)
    if form.is_valid():
        # row_object = models.Employee.objects.filter(**form.cleaned_data).first()
        txt_username = form.cleaned_data["username"]
        txt_password = form.cleaned_data["password"]

        row_object = models.Employee.objects.filter(
            name=txt_username, password=txt_password
        ).first()
        if row_object is not None:
            request.session["info"] = {"id": row_object.pk, "name": row_object.name}
            return redirect("/user/list/")

    form.add_error(None, "Wrong username or password")
    return render(request, "login.html", {"form": form})


def logout(request: HttpRequest):
    request.session.flush()
    return redirect("/login/")
