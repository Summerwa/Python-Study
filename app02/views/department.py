from dataclasses import fields
import datetime
from time import timezone
from tkinter import Widget
from typing import ReadOnly
from venv import create
from django import forms
from django.http import HttpRequest
from django.shortcuts import redirect, render
from requests import options
from app02 import models
from django.utils import timezone
from django.core.validators import RegexValidator
from bootstrap_datepicker_plus.widgets import DatePickerInput


# Create your views here.
def depart_list(request):
    depart_list = models.Department.objects.all()
    return render(request, "depart_list.html", {"depart_list": depart_list})


def depart_add(request: HttpRequest):
    if request.method == "GET":
        return render(request, "depart_add.html")

    title = request.POST.get("title")
    models.Department.objects.create(title=title)
    return redirect("/depart/list")


def depart_delete(request: HttpRequest):
    nid = request.GET.get("nid")
    models.Department.objects.filter(id=nid).delete()
    return redirect("/depart/list")


def depart_edit(request: HttpRequest, nid):
    if request.method == "GET":
        depart = models.Department.objects.filter(id=nid).first()
        return render(request, "depart_edit.html", {"depart": depart})

    title = request.POST.get("title")
    models.Department.objects.filter(id=nid).update(title=title)
    return redirect("/depart/list")
