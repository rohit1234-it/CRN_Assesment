from django.shortcuts import render
from rest_framework import viewsets
from .models import Products
from .serializer import Productserializer


# Create your views here.
class productViewset(viewsets.ModelViewSet):
    queryset=Products.objects.all()
    serializer_class=Productserializer
