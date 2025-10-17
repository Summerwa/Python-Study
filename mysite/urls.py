"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import path
from app02.views import department, user, pretty_number, login

urlpatterns = [
    # Department Management
    path("depart/list/", department.depart_list),
    path("depart/add/", department.depart_add),
    path("depart/delete/", department.depart_delete),
    path("depart/<int:nid>/edit/", department.depart_edit),
    # User Management
    path("user/list/", user.user_list),
    path("user/add/", user.user_add),
    path("user/model/form/add/", user.user_add_model_form),
    path("user/<int:nid>/edit/", user.user_edit),
    path("user/<int:nid>/delete/", user.user_delete),
    # Prettry Number Management
    path("number/list/", pretty_number.number_list),
    path("number/add/", pretty_number.number_add),
    path("number/<int:nid>/edit/", pretty_number.number_edit),
    path("number/<int:nid>/delete/", pretty_number.number_delete),
    # login
    path("login/", login.login),
    path("logout/", login.logout),
]
