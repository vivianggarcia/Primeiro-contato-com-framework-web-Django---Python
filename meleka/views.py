from django.shortcuts import render

from django.http import HttpRequest
# Create your views here.

def index(request):
    return HttpRequest("Olá vc está no index!!!")

def ola (request):
    return HttpRequest("Olá mundo!!!")