# Importamos el servicio principal
from servicios.restaurante import Restaurante
# Importamos los modelos para poder instanciar objetos
from modelos.producto import Producto
from modelos.cliente import Cliente

def ejecutar_sistema():
    # 1. Crear la instancia del servicio principal
    mi_restaurante = Restaurante("El rincón Amazónico")

    print("--- REGISTRANDO DATOS EN EL SISTEMA ---")
    
    # 2. Crear objetos de tipo Producto y agregarlos al restaurante
    plato1 = Producto("Maito de Pescado", 8.50, "Plato Fuerte")
    plato2 = Producto("Chicha de Chonta", 2.00, "Bebida")
    plato3 = Producto("Volquetero", 6.00, "Plato Fuerte")
    
    mi_restaurante.agregar_producto(plato1)
    mi_restaurante.agregar_producto(plato2)
    mi_restaurante.agregar_producto(plato3)

    # 3. Crear objetos de tipo Cliente y registrarlos
    cliente1 = Cliente("1712345678", "Aytanna Párraga", 4)
    cliente2 = Cliente("1608765432", "Abel Rivas", 2)
    
    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    # 4. Mostrar toda la información en la consola de forma organizada
    mi_restaurante.mostrar_estado_restaurante()

# Punto de entrada estándar de Python
if __name__ == "__main__":
    ejecutar_sistema()