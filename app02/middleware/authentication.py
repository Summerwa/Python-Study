from django.http import HttpRequest
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import redirect
from django.utils.deprecation import MiddlewareMixin


class AuthenticationMiddleware(MiddlewareMixin):
    def process_request(self, request: HttpRequest):
        if request.path == "/login/":
            return

        info = request.session.get("info")

        print("info", info)
        if info:
            return  # 继续

        return redirect("/login/")
