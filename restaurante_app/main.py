"""Punto de entrada principal del sistema básico de gestión de restaurante."""

# Importación de modelos y servicio principal
from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main():
    """Crea objetos de ejemplo y demuestra el funcionamiento del sistema."""
    # Creación del objeto principal que gestionará el restaurante
    restaurante = Restaurante("Sabores del Mar", "Av. Principal 123")

    # Creación de objetos Producto (platos, bebidas y postres)
    productos = [
        Producto("P01", "Encebollado Mixto", "Plato fuerte", 5.50),
        Producto("P02", "Ceviche de Camarón", "Plato fuerte", 7.25),
        Producto("P03", "Jugo de Maracuyá", "Bebida", 1.75),
        Producto("P04", "Flan de Coco", "Postre", 2.50, disponible=False),
    ]

    # Registro de productos en el restaurante
    for producto in productos:
        restaurante.agregar_producto(producto)

    # Creación de objetos Cliente
    clientes = [
        Cliente("C01", "María Gómez", "0991234567", "maria.gomez@correo.com"),
        Cliente("C02", "Carlos Vera", "0987654321", "carlos.vera@correo.com"),
    ]

    # Registro de clientes en el restaurante
    for cliente in clientes:
        restaurante.registrar_cliente(cliente)

    # Información general inicial
    print("=== SISTEMA DE GESTIÓN DE RESTAURANTE ===")
    print(restaurante)
    restaurante.mostrar_menu()
    restaurante.mostrar_clientes()

    # Actualización de información de un producto
    print("\n--- ACTUALIZACIÓN DE PRODUCTOS ---")
    productos[0].actualizar_precio(6.00)
    print(f"Precio actualizado: {productos[0]}")

    # Registro de pedidos (incluye una prueba con un producto agotado)
    print("\n--- REGISTRO DE PEDIDOS ---")
    restaurante.registrar_pedido("C01", "P01")
    restaurante.registrar_pedido("C01", "P03")
    restaurante.registrar_pedido("C02", "P02")
    restaurante.registrar_pedido("C02", "P04")

    # Reactivación de un producto agotado y nuevo pedido
    productos[3].cambiar_disponibilidad(True)
    print(f"Disponibilidad actualizada: {productos[3]}")
    restaurante.registrar_pedido("C02", "P04")

    # Estado final del restaurante y resumen de pedidos
    restaurante.mostrar_clientes()
    restaurante.mostrar_resumen_pedidos()


if __name__ == "__main__":
    main()
