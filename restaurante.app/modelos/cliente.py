class Cliente:
#Constructor de la clase Cliente
    def __init__(self, cedula, nombre, mesa):
        self.cedula = cedula
        self.nombre = nombre
        self.mesa = mesa

    def __str__(self):
#Representación en texto del cliente
        return f"Cliente: {self.nombre} | Cédula: {self.cedula} | Mesa: {self.mesa}"