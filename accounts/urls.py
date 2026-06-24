from django.urls import path
from .views import *

urlpatterns = [
    path('register/', registration, name='register'),
    path('login/', sign_in, name='login'),
    path('logout/', sign_out, name='logout'),
]
