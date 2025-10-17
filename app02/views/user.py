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

from app02.utils.boostrap import BootstrapModelForm


def user_list(request):
    user_list = models.Employee.objects.all()
    return render(request, "user_list.html", {"user_list": user_list})


def user_add(request: HttpRequest):
    if request.method == "GET":
        gender_list = models.Employee.gender_choice
        depart_list = models.Department.objects.all()

        print("gender: ", gender_list)
        context = {"gender_list": gender_list, "depart_list": depart_list}
        return render(request, "user_add.html", context)

    name = request.POST.get("name")
    password = request.POST.get("password")
    age = request.POST.get("age")
    account = request.POST.get("account")
    created_time = request.POST.get("created_time")
    gender = request.POST.get("gender")
    depart_id = request.POST.get("depart_id")
    models.Employee.objects.create(
        name=name,
        password=password,
        age=age,
        account=account,
        created_time=created_time,
        gender=gender,
        depart_id=depart_id,
    )
    return redirect("/user/list")


class EmployeeModelForm(BootstrapModelForm):

    # 写额外的验证逻辑
    name = forms.CharField(
        min_length=3,
        max_length=100,
        required=True,
    )

    class Meta:
        model = models.Employee
        fields = [
            "name",
            "password",
            "age",
            "account",
            "created_time",
            "gender",
            "depart",
        ]
        widgets = {
            "created_time": DatePickerInput(options={"format": "YYYY-MM-DD"})
        }  # 为字段指定组件


def user_add_model_form(request):
    if request.method == "GET":
        form = EmployeeModelForm()
        return render(request, "user_add_model_form.html", {"form": form})

    form = EmployeeModelForm(request.POST)

    print("Raw POST data:", request.POST)  # 打印整个POST字典
    # 或者专门打印日期字段的值
    print("Created_time value:", request.POST.get("created_time"))

    if form.is_valid():
        form.save()
        return redirect("/user/list")

    return render(request, "user_add_model_form.html", {"form": form})


def user_edit(request, nid):
    user = models.Employee.objects.filter(id=nid).first()
    if request.method == "GET":
        form = EmployeeModelForm(instance=user)
        return render(request, "user_edit.html", {"form": form})

    form = EmployeeModelForm(data=request.POST, instance=user)
    if form.is_valid():
        form.save()
        return redirect("/user/list")

    return render(request, "user_edit.html", {"form": form})


def user_delete(request, nid):
    models.Employee.objects.filter(id=nid).delete()
    return redirect("/user/list")
