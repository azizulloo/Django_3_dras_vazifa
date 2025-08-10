from django.shortcuts import render
from django.http import HttpRequest, HttpResponse

from .models import Car, Brand

# Create your views here.


def index(request:HttpRequest):
    brands=Brand.objects.all()
    text="<h1 align='center'>Mashinalar ro'yhati...</h1>"
    for brand in brands:
        text+=f"<p><b>Title:</b> {brand.title}</p> <p><b>Price:</b> {brand.price}</p> <p><b>Color:</b> {brand.color}</p><br>"
    return HttpResponse(text)


def brand(request:HttpRequest):
    brands=Brand.objects.all()
    brandss="<h1 align='center'>Brendlar ro'yhati...</h1>"
    for brand in brands:
        brandss+=f"<p><b>Title:</b> {brand.title}</p>"
    return HttpResponse(brandss)


def car(request:HttpRequest):
    cars=Car.objects.all()
    carss=""
    for car in cars:
        carss+=f"<p><b>Car:</b> {car.name}</p>"
    return HttpResponse(carss)