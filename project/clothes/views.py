from django.shortcuts import render
from django.http import HttpResponse, HttpRequest

# Create your views here.
def home(requests: HttpRequest):
    return HttpResponse('<h1 style="text-align: center;">Home Page</h1>')

def about(requests: HttpRequest):
    return HttpResponse('<h1 style="color: red; text-align: center;">404 ERROR</h1>')

def contact(requests: HttpRequest):
    return HttpResponse('<a href="https://t.me/OffLocks" style="color: red; text-align: center;">Telegram</a>')