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


def number_list(request):
    query_data = request.GET.get("query", "")

    queryset = (
        models.PrettyNumber.objects.all()
        .filter(mobile__contains=query_data)
        .order_by("mobile")
    )
    return render(
        request, "number_list.html", {"number_list": queryset, "query_data": query_data}
    )


class PrettyNumberModelForm(BootstrapModelForm):
    mobile = forms.CharField(
        label="MobileNumber",
        validators=[RegexValidator(r"^1\d{10}$", "Mobile Number Wrong Format")],
        max_length=11,
    )

    class Meta:
        model = models.PrettyNumber
        fields = ["mobile", "price", "level", "status"]

    def clean_mobile(self):
        txt_mobile = self.cleaned_data["mobile"]

        if models.PrettyNumber.objects.filter(mobile=txt_mobile).exists():
            raise forms.ValidationError("Mobile Number Already Exist!")

        return txt_mobile


def number_add(request: HttpRequest):
    if request.method == "GET":
        form = PrettyNumberModelForm()
        return render(request, "number_add.html", {"form": form})

    form = PrettyNumberModelForm(data=request.POST)
    if form.is_valid():
        # form.instance.created_time = timezone.now()
        form.save()
        return redirect("/number/list")

    return render(request, "number_add.html", {"form": form})


class PrettyNumberEditModelForm(BootstrapModelForm):
    # mobile = forms.CharField(label="MobileNumber", disabled=True)
    mobile = forms.CharField(
        label="Mobile Number", widget=forms.TextInput(attrs={"readonly": "readonly"})
    )

    class Meta:
        model = models.PrettyNumber
        fields = ["mobile", "price", "level", "status"]

    def clean_mobile(self):
        submitted_mobile = self.cleaned_data["mobile"]
        original_mobile = getattr(self.instance, "mobile", None)

        # mobile_exist = (
        #     models.PrettyNumber.objects.exclude(id=self.instance.pk)
        #     .filter(mobile=submitted_mobile)
        #     .exists()
        # )
        # if mobile_exist:
        #     raise forms.ValidationError("Mobile Number Already Exist!")

        # 关键验证：如果是在编辑一个已存在的对象，并且原始值存在
        if self.instance.pk and original_mobile:
            # 检查提交的值是否与数据库中的原始值一致
            if submitted_mobile != original_mobile:
                # 如果不一致，说明值可能被篡改了，抛出一个验证错误
                raise forms.ValidationError("Mobile number cannot be modified.")

        return submitted_mobile


def number_edit(request, nid):
    pretty_number = models.PrettyNumber.objects.filter(id=nid).first()
    if request.method == "GET":
        form = PrettyNumberEditModelForm(instance=pretty_number)
        return render(request, "number_edit.html", {"form": form})

    form = PrettyNumberEditModelForm(data=request.POST, instance=pretty_number)
    if form.is_valid():
        form.save()
        return redirect("/number/list")

    return render(request, "number_add.html", {"form": form})


def number_delete(request, nid):
    models.PrettyNumber.objects.filter(id=nid).delete()
    return redirect("/number/list")
