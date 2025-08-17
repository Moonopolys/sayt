from django.shortcuts import render
from django.http import HttpResponse, HttpRequest

# Create your views here.


def home(requests: HttpRequest):
    return HttpResponse('<h1 style="color: green; text-align: center;">Hush kelibsiz marketimizga</h1>')


def about(requests: HttpRequest):
    return HttpResponse('<h1 style="color: red; text-align: center;">Bu supermarket</h1>')

def contact(requests: HttpRequest):
    return HttpResponse('<a href="https:/instagram.com" style="color: red; text-align: center;">Instagram</a>')