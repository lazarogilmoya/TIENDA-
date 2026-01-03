
from django.forms import ModelForm
from .models import Encargo

class EncargoForm(ModelForm):
    class Meta:
        model = Encargo
        fields = ['nombre', 'email', 'mensaje']
