from django.forms import ModelForm
from .models import *

class CarCreateForm(ModelForm):
    class Meta:
        model = Car
        fields = '__all__'


class CarUpdateForm(ModelForm):
    class Meta:
        model = Car
        fields = '__all__'
