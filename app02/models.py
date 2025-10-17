from decimal import Decimal
from random import choice
from django.db import models


# Create your models here.
class Department(models.Model):
    title = models.CharField(verbose_name="Department Name", max_length=32)

    def __str__(self) -> str:
        return self.title


class Employee(models.Model):
    name = models.CharField(verbose_name="Employee Name", max_length=32)
    password = models.CharField(verbose_name="Employee Password", max_length=32)
    age = models.IntegerField(verbose_name="Age")
    account = models.DecimalField(
        verbose_name="Account Balance",
        max_digits=10,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    created_time = models.DateField(verbose_name="Onboarding Time")

    gender_choice = ((1, "Male"), (2, "Female"))
    gender = models.SmallIntegerField(verbose_name="Gender", choices=gender_choice)

    # 两种方式
    # depart = models.ForeignKey(to="Department", to_field="id", on_delete=models.CASCADE)
    depart = models.ForeignKey(
        to="Department", to_field="id", null=True, blank=True, on_delete=models.SET_NULL
    )


class PrettyNumber(models.Model):
    mobile = models.CharField(verbose_name="Mobile Number", max_length=11)
    price = models.DecimalField(
        verbose_name="Price", max_digits=12, decimal_places=2, default=Decimal("0.00")
    )

    level_choices = ((1, "First Level"), (2, "Second Level"), (3, "Third Level"))
    level = models.SmallIntegerField("Level", choices=level_choices, default=1)

    status_choice = ((1, "Used"), (2, "Not Used"))
    status = models.SmallIntegerField(
        verbose_name="Status", choices=status_choice, default=2
    )

    created_time = models.DateTimeField(verbose_name="Created Time", auto_now_add=True)
