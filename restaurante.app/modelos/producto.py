class Producto:
#Constructor de la clase Producto
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def __str__(self):
#Representación en texto del producto.
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f}"