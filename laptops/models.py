from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

# laptops/models.py
from django.db import models

class Laptop(models.Model):
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    moneda = models.CharField(max_length=3, default='USD')


    condicion = models.CharField(
        max_length=50,
        default="Impecable"
    )

    procesador = models.CharField(
        max_length=150
    )

    ram = models.CharField(
        max_length=50
    )

    almacenamiento = models.CharField(
        max_length=50
    )

    grafico = models.CharField(
        max_length=100,
        blank=True
    )

    pantalla = models.CharField(
        max_length=50,
        blank=True
    )

    bateria = models.CharField(
        max_length=50,
        blank=True
    )

    puertos = models.TextField(
        blank=True
    )

    descripcion = models.TextField()

    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    imagen = models.ImageField(
        upload_to='laptops/',
        blank=True,
        null=True
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.marca} {self.modelo}"


class Electrodomestico(models.Model):
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    imagen = models.ImageField(upload_to='electrodomesticos/', blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.marca} {self.modelo}"

class Encargo(models.Model):
    laptop = models.ForeignKey(Laptop, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    fecha = models.DateTimeField(auto_now_add=True)

class Interesado(models.Model):
    nombre = models.CharField(max_length=100, default="Desconocido")
    email = models.EmailField()
    producto = models.CharField(max_length=100, default="Desconocido")  # opcional

class Pedido(models.Model):
    usuario = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    laptop = models.ForeignKey(Laptop, on_delete=models.CASCADE)
    fecha = models.DateTimeField(auto_now_add=True)


