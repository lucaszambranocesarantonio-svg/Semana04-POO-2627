"""Servicio encargado de gestionar las operaciones principales del restaurante."""

# Importación de las clases del paquete de modelos
from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Administra el catálogo de productos, los clientes y sus pedidos."""

    def __init__(self, nombre, direccion):
        """Inicializa la información del restaurante y sus colecciones."""
        self.nombre = nombre
        self.direccion = direccion
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Agrega un objeto Producto si su código no está registrado."""
        if not isinstance(producto, Producto):
            print("Error: el objeto proporcionado no es un Producto válido.")
            return False

        if self.buscar_producto(producto.codigo) is not None:
            print(f"Ya existe un producto con el código {producto.codigo}.")
            return False

        self.productos.append(producto)
        return True

    def registrar_cliente(self, cliente):
        """Registra un objeto Cliente si su identificador no existe aún."""
        if not isinstance(cliente, Cliente):
            print("Error: el objeto proporcionado no es un Cliente válido.")
            return False

        if self.buscar_cliente(cliente.id_cliente) is not None:
            print(f"Ya existe un cliente con el ID {cliente.id_cliente}.")
            return False

        self.clientes.append(cliente)
        return True

    def buscar_producto(self, codigo):
        """Busca un producto por su código y lo devuelve; si no existe, retorna None."""
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def buscar_cliente(self, id_cliente):
        """Busca un cliente por su ID y lo devuelve; si no existe, retorna None."""
        for cliente in self.clientes:
            if cliente.id_cliente == id_cliente:
                return cliente
        return None

    def registrar_pedido(self, id_cliente, codigo_producto):
        """Asocia un producto disponible al pedido de un cliente registrado."""
        cliente = self.buscar_cliente(id_cliente)
        producto = self.buscar_producto(codigo_producto)

        if cliente is None:
            print(f"No se encontró el cliente con ID {id_cliente}.")
            return False

        if producto is None:
            print(f"No se encontró el producto con código {codigo_producto}.")
            return False

        if not producto.disponible:
            print(f"El producto '{producto.nombre}' no está disponible actualmente.")
            return False

        cliente.agregar_pedido(producto)
        print(f"Pedido registrado: {cliente.nombre} ordenó '{producto.nombre}'.")
        return True

    def mostrar_menu(self):
        """Imprime en consola el listado de productos registrados."""
        print(f"\n--- MENÚ DE {self.nombre.upper()} ---")
        if not self.productos:
            print("No hay productos registrados.")
            return

        for producto in self.productos:
            print(f"  {producto}")

    def mostrar_clientes(self):
        """Imprime en consola los clientes registrados en el restaurante."""
        print(f"\n--- CLIENTES REGISTRADOS ({len(self.clientes)}) ---")
        if not self.clientes:
            print("No hay clientes registrados.")
            return

        for cliente in self.clientes:
            print(f"  {cliente}")

    def mostrar_resumen_pedidos(self):
        """Muestra los pedidos acumulados de cada cliente y el total general."""
        print("\n--- RESUMEN DE PEDIDOS ---")
        total_general = 0.0
        for cliente in self.clientes:
            cliente.mostrar_pedidos()
            total_general += cliente.calcular_total()
        print(f"\nTotal general facturado: ${total_general:.2f}")

    def __str__(self):
        """Devuelve una representación textual resumida del restaurante."""
        return (
            f"Restaurante: {self.nombre} | "
            f"Dirección: {self.direccion} | "
            f"Productos: {len(self.productos)} | "
            f"Clientes: {len(self.clientes)}"
        )
