
from django.urls import path
from . import auth

urlpatterns = [
    path('hello/', auth.say_hello),
]
