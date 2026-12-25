"""Modelo que representa a un cliente del restaurante."""


class Cliente:
    """Representa a una persona registrada que realiza pedidos en el restaurante."""

    def __init__(self, id_cliente, nombre, telefono, correo):
        """Inicializa los datos del cliente y su lista de productos pedidos."""
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo
        self.pedidos = []

    def agregar_pedido(self, producto):
        """Agrega un producto a la lista de pedidos del cliente."""
        self.pedidos.append(producto)

    def calcular_total(self):
        """Calcula el valor total de los productos pedidos por el cliente."""
        total = 0.0
        for producto in self.pedidos:
            total += producto.precio
        return total

    def mostrar_pedidos(self):
        """Muestra en consola el detalle de los pedidos realizados por el cliente."""
        if not self.pedidos:
            print(f"  {self.nombre} aún no tiene pedidos registrados.")
            return

        print(f"  Pedidos de {self.nombre}:")
        for producto in self.pedidos:
            print(f"    - {producto.nombre} (${producto.precio:.2f})")
        print(f"    Total a pagar: ${self.calcular_total():.2f}")

    def __str__(self):
        """Devuelve una representación legible del cliente como texto."""
        return (
            f"[{self.id_cliente}] {self.nombre} | "
            f"Tel: {self.telefono} | "
            f"Correo: {self.correo} | "
            f"Pedidos: {len(self.pedidos)} (${self.calcular_total():.2f})"
        )
