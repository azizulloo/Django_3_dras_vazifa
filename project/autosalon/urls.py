from django.urls import path
from .views import index, brand, car


urlpatterns = [
    path('', index, name="index"),
    path('brands/', brand, name="brand"),
    path('cars/', car, name="car"),
]
