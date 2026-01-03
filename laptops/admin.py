from django.contrib import admin
from .models import (
    Categoria,
    Laptop,
    Encargo,
    Pedido,
    Interesado,
    Electrodomestico,
)

# =============================
# Títulos del panel
# =============================
admin.site.site_header = "Tienda de Laptops MA3"
admin.site.site_title = "Panel de Administración - Laptops MA3"
admin.site.index_title = "Bienvenido al Panel de Laptops MA3"

# =============================
# Categoria
# =============================
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    search_fields = ('nombre',)

# =============================
# Laptop (AJUSTADO A TU MODELO)
# =============================
@admin.register(Laptop)
class LaptopAdmin(admin.ModelAdmin):
    list_display = (
        'marca',
        'modelo',
        'condicion',
        'procesador',
        'ram',
        'almacenamiento',
        'precio_usd',
    )

    search_fields = (
        'marca',
        'modelo',
        'procesador',
        'descripcion',
    )

    ordering = ('-id',)

    def precio_usd(self, obj):
        return f"{obj.precio} {obj.moneda}"

    precio_usd.short_description = "Precio"


# =============================
# Electrodomésticos
# =============================
@admin.register(Electrodomestico)
class ElectrodomesticoAdmin(admin.ModelAdmin):
    list_display = (
        'marca',
        'modelo',
        'precio',
    )
    search_fields = (
        'marca',
        'modelo',
    )

# =============================
# Encargos
# =============================
@admin.register(Encargo)
class EncargoAdmin(admin.ModelAdmin):
    list_display = (
        'laptop',
        'nombre',
        'email',
        'fecha',
    )
    list_filter = ('fecha',)
    search_fields = (
        'nombre',
        'email',
        'laptop__marca',
        'laptop__modelo',
    )

# =============================
# Pedidos
# =============================
@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = (
        'usuario',
        'laptop',
        'fecha',
    )
    list_filter = ('fecha',)
    search_fields = (
        'usuario__username',
        'laptop__marca',
        'laptop__modelo',
    )

# =============================
# 🔧 REPARACIONES (Interesado)
# =============================
@admin.register(Interesado)
class InteresadoAdmin(admin.ModelAdmin):
    list_display = (
        'nombre',
        'email',
        'producto',
    )
    search_fields = (
        'nombre',
        'email',
        'producto',
    )
