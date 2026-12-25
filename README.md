# Sistema Básico de Gestión de Restaurante (POO en Python)

**Asignatura:** Programación Orientada a Objetos — Semana 4  
**Estudiante:** [Nombre completo del estudiante]

## Descripción del sistema

Este proyecto implementa un sistema básico de gestión para un restaurante aplicando los fundamentos de la Programación Orientada a Objetos (POO) en Python: clases, objetos, constructores (`__init__`), atributos, métodos, representación en texto (`__str__`), importaciones y organización modular.

El sistema permite:

- Registrar productos del menú (platos, bebidas y postres) con su código, nombre, categoría, precio y disponibilidad.
- Actualizar el precio y la disponibilidad de los productos.
- Registrar clientes con sus datos básicos y llevar el control de sus pedidos.
- Asociar pedidos a clientes verificando que tanto el cliente como el producto existan y que el producto esté disponible.
- Mostrar en consola el menú, los clientes registrados y el resumen total de pedidos.

## Estructura del proyecto

```text
Semana04-POO-2627/
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

### Responsabilidad de cada carpeta y archivo

- **`restaurante_app/modelos/producto.py`**: Define la clase `Producto`, que representa un plato, bebida o postre del restaurante, con métodos para actualizar su precio, cambiar su disponibilidad y mostrar su información mediante `__str__()`.
- **`restaurante_app/modelos/cliente.py`**: Define la clase `Cliente`, que almacena los datos de cada cliente y sus pedidos, permitiendo agregar productos, calcular el total y listar sus consumos.
- **`restaurante_app/servicios/restaurante.py`**: Define la clase `Restaurante`, encargada de coordinar y administrar los productos, los clientes y el registro de pedidos, además de mostrar reportes organizados en consola.
- **`restaurante_app/main.py`**: Punto de arranque del programa. Importa los modelos y el servicio, crea los objetos de ejemplo, ejecuta las operaciones principales y presenta los resultados en consola.

## Ejecución

Desde la raíz del repositorio:

```bash
python restaurante_app/main.py
```

También puede ejecutarse entrando a la carpeta `restaurante_app`:

```bash
cd restaurante_app
python main.py
```

## Reflexión sobre la modularización

Modularizar un proyecto de software y separar responsabilidades permite que cada archivo cumpla una función clara y específica. En lugar de concentrar toda la lógica en un solo archivo difícil de leer, dividir el sistema en **modelos** (datos y comportamiento de cada entidad), **servicios** (gestión y reglas del negocio) y un **punto de entrada** (`main.py`) facilita la comprensión, el mantenimiento y la escalabilidad del código. Además, hace posible reutilizar clases en otros contextos, detectar errores con mayor rapidez y trabajar en equipo de manera ordenada.
