from django.shortcuts import render

# Create your views here.
from django.shortcuts import render 
from django.http import HttpResponse 
def home(request):
    return render(request, "SUB/dashboard.html")
def about(request):
    return HttpResponse("A propos de nous")
def catalogue(request):
    return render(request, "SUB/catalogue.html" )
