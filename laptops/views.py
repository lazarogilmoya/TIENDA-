from django.shortcuts import render, get_object_or_404, redirect
from .models import Laptop, Electrodomestico, Encargo, Interesado

# Número fijo de WhatsApp
NUMERO_WHATSAPP = "+5351503872"

# Página principal / Catálogo
def index(request):
    laptops = Laptop.objects.all()
    electrodomesticos = Electrodomestico.objects.all()

    total_cards = 21
    laptop_placeholders = max(0, total_cards - laptops.count())
    electro_placeholders = max(0, total_cards - electrodomesticos.count())

    return render(request, 'laptops/index.html', {
        'laptops': laptops,
        'placeholders': range(laptop_placeholders),
        'electrodomesticos': electrodomesticos,
        'electro_placeholders': range(electro_placeholders),
        'numero_whatsapp': NUMERO_WHATSAPP,
    })

# Página individual de laptop
def detalle_laptop(request, id):
    laptop = get_object_or_404(Laptop, id=id)
    return render(request, 'laptops/detalle_laptop.html', {
        'laptop': laptop,
        'numero_whatsapp': NUMERO_WHATSAPP,
    })

# Manejar formulario de encargo
def hacer_encargo(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre", "").strip()
        email = request.POST.get("email", "").strip()

        if nombre and email:
            Encargo.objects.create(
                nombre=nombre,
                email=email,
                laptop_id=request.POST.get("laptop_id")
            )
        return redirect('index')

# Formulario de interés / avísame
def tienda(request):
    if request.method == "POST":
        email = request.POST.get("email")
        producto = request.POST.get("producto")

        if email and producto:
            Interesado.objects.create(email=email, producto=producto)
            return redirect("index")

    laptops = Laptop.objects.all()
    return render(request, "tienda.html", {
        "laptops": laptops,
        "numero_whatsapp": NUMERO_WHATSAPP,
    })
