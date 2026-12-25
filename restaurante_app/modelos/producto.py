"""Modelo que representa un producto (plato, bebida o postre) del restaurante."""


class Producto:
    """Representa un producto disponible en el menú del restaurante."""

    def __init__(self, codigo, nombre, categoria, precio, disponible=True):
        """Inicializa los atributos principales del producto."""
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = float(precio)
        self.disponible = disponible

    def actualizar_precio(self, nuevo_precio):
        """Actualiza el precio del producto si el nuevo valor es positivo."""
        if nuevo_precio <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        self.precio = float(nuevo_precio)

    def cambiar_disponibilidad(self, disponible):
        """Cambia el estado de disponibilidad del producto en el menú."""
        self.disponible = bool(disponible)

    def __str__(self):
        """Devuelve una representación legible del producto como texto."""
        estado = "Disponible" if self.disponible else "Agotado"
        return (
            f"[{self.codigo}] {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f} | "
            f"Estado: {estado}"
        )
