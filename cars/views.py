from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from .models import *
from .forms import *


# Create your views here.

def cars(request):
    car = Car.objects.all()
    context = {
        'cars': car,
    }
    return render(request, 'cars.html', context)

def car_create(request):
    if request.method == 'POST':
        form = CarCreateForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('cars')
    else:
        form = CarCreateForm()

    context = {
        'form': form,
    }
    return render(request, 'car_create.html', context)


def cars_detail(request, pk):
    car = get_object_or_404(Car, id=pk)
    context = {
        'cars': car,
    }
    return render(request, 'cars_detail.html', context)

def car_update(request, pk):
    car = get_object_or_404(Car, id=pk)
    if request.method == 'POST':
        form = CarUpdateForm(request.POST, request.FILES, instance=car)
        if form.is_valid():
            form.save()
            return redirect('cars')
    else:
        form = CarUpdateForm(instance=car)

    context = {
        'form': form,
    }
    return render(request, 'car_update.html', context)

def car_delete(request, pk):
    car = get_object_or_404(Car, id=pk)
    if request.method == 'POST':
        car.delete()
        return redirect('cars')

    return render(request, 'car_delete.html')
