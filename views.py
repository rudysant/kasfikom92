from django.shortcuts import render
from .models import Transaksi

def home(request):
 return render(request, 'base.html')   
