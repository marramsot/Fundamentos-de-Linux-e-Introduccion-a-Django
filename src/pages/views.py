import os

from django import get_version
from django.conf import settings
from django.shortcuts import render

from .clases import producto, cliente


def home(request):
    context = {
        "debug": settings.DEBUG,
        "django_ver": get_version(),
        "python_ver": os.environ["PYTHON_VERSION"],
        "producto": producto,
        "cliente": cliente,
    }

    return render(request, "pages/home.html", context)