from django.shortcuts import render
from django.http import HttpResponse
from . import config

# Create your views here.

def say_hello(req):
    "Hello"
    "how are you oding?"
    return render(req,template_name=config.TEMPLATES["HOUSE"],context={
        "AGE":20,
        "NAME":"ADEDOYIN",
        "SEX":"MALE"
        
    })
 