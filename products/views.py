from django.shortcuts import render, get_object_or_404
from .models import *

# Create your views here.

def main(request):
    product = Product.objects.all()
    context = {
        'products': product,
    }
    return render(request, 'main.html', context)

