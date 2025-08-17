from django.shortcuts import render
from django.http import HttpResponse, HttpRequest

# Create your views here.
def home(requests: HttpRequest):
    return HttpResponse('<h1 style="color: Blue; text-align: center;">Home Page</h1>')

def about(requests: HttpRequest):
    return HttpResponse('<h1 style="color: yellow; text-align: center;">Bu kutbxona sayt</h1>')

def contact(requests: HttpRequest):
    return HttpResponse('<h2 style="color: red; text-align: center;">+998 99 999 99 99</h2>')