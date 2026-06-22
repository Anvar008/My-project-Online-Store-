from django.urls import path
from .views import *

urlpatterns = [
    path('cars/', cars, name='cars'),
    path('cars_detail/<int:pk>/', cars_detail, name='cars_detail'),
    path('car_delete/<int:pk>/', car_delete, name='car_delete'),
    path('car_create/', car_create, name='car_create'),
    path('car_update/<int:pk>/', car_update, name='car_update'),
]
