from django.urls import path
from . import views

urlpatterns = [
    # Página principal
    path('', views.index, name='index'),

    # Página individual de laptop
    path('laptop/<int:id>/', views.detalle_laptop, name='detalle_laptop'),

    # Formulario de encargo/banner
    path('hacer_encargo/', views.hacer_encargo, name='hacer_encargo'),
    
    path("", views.tienda, name="tienda"),

]

