# Sistema de Gestión de Restaurante (POO Modular)

**Estudiante:** Aytanna Scarleth Párraga Lobato
**Asignatura:** Programación Orientada a Objetos - Semana 4  
**Institución:** Universidad Estatal Amazónica  

## Descripción del Sistema
Este es un sistema básico para la gestión de un restaurante desarrollado en Python, aplicando los fundamentos de la Programación Orientada a Objetos (POO). El sistema permite registrar productos del menú (platos y bebidas) y clientes asignados a mesas, todo centralizado y administrado a través de un módulo de servicios.

## Estructura del Proyecto
El proyecto se organiza bajo una estructura modular que separa estrictamente las responsabilidades:

restaurante_app/
├── modelos/
│   ├── producto.py    <- Clase Producto (entidad del menú)
│   └── cliente.py     <- Clase Cliente (entidad del consumidor)
├── servicios/
│   └── restaurante.py <- Clase Restaurante (lógica de negocio y gestión)
└── main.py            <- Punto de arranque y coordinación del programa

Modularizar el software y aplicar la separación de responsabilidades es indispensable para el desarrollo moderno por varias razones:

Mantenibilidad: Si hay un error en cómo se calcula el precio de un producto, sabemos exactamente que debemos ir a modelos/producto.py sin alterar el resto del sistema.

Escalabilidad: Si en el futuro el restaurante necesita agregar "Facturas" o "Proveedores", simplemente se crean nuevos módulos en la carpeta correspondiente sin generar un código espagueti.

Trabajo en equipo: Facilita que múltiples desarrolladores trabajen en distintas partes del sistema de manera simultánea sin pisarse el código entre sí.