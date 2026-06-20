# servicios/restaurante.py
# Importamos las clases desde la carpeta modelos
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre_restaurante):
        #Constructor del servicio que administra el restaurante.
        self.nombre_restaurante = nombre_restaurante
        self.menu = []        # Lista para almacenar objetos de tipo Producto
        self.clientes = []    # Lista para almacenar objetos de tipo Cliente

    def agregar_producto(self, producto):
        #Agrega un nuevo producto al menú.
        self.menu.append(producto)
        print(f"✔ Producto registrado: {producto.nombre}")

    def registrar_cliente(self, cliente):
        #Registra un cliente en una mesa.
        self.clientes.append(cliente)
        print(f"✔ Cliente registrado: {cliente.nombre}")

    def mostrar_estado_restaurante(self):
        #Muestra en consola la información organizada del restaurante.
        print(f"\n--- REPORTE GENERAL DE: {self.nombre_restaurante.upper()} ---")
        
        print("\n=== MENÚ DISPONIBLE ===")
        if not self.menu:
            print("No hay productos en el menú.")
        for prod in self.menu:
            print(f" - {prod}")  # Llama automáticamente al __str__ de Producto

        print("\n=== CLIENTES EN SALA ===")
        if not self.clientes:
            print("No hay clientes registrados en este momento.")
        for cli in self.clientes:
            print(f" - {cli}")   # Llama automáticamente al __str__ de Cliente
        print("-" * 40)