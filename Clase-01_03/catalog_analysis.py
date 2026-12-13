catalogo = [
    {
        "nombre": "Guantes de nitrilo",
        "categoria": "Protección",
        "precio": 8.50,
        "stock": 120
    },
    {
        "nombre": "Mascarillas quirúrgicas",
        "categoria": "Protección",
        "precio": 5.00,
        "stock": 300
    },
    {
        "nombre": "Jeringas 10 ml",
        "categoria": "Instrumental",
        "precio": 3.25,
        "stock": 0
    },
    {
        "nombre": "Gasas estériles",
        "categoria": "Curación",
        "precio": 4.75,
        "stock": 80
    }
]


def mostrar_catalogo():
    for producto in catalogo:
        print("----------------------")
        print(f"Nombre: {producto['nombre']}")
        print(f"Categoría: {producto['categoria']}")
        print(f"Precio: ${producto['precio']}")
        print(f"Stock: {producto['stock']}")


def producto_disponible():
    for producto in catalogo:
        if producto["stock"] > 0:
            print(producto["nombre"])


def producto_bajo(catalogo, limite=10):
    for producto in catalogo:
        if producto["stock"] < limite:
            print(f"Producto: {producto['nombre']}")
            print(f"Stock: {producto['stock']}")
            print("Estado: Stock bajo")


def calcular_valor_inventario(catalogo):
    total = 0

    for producto in catalogo:
        total += producto["stock"] * producto["precio"]

    return total


def contar_productos_agotados():
    total = 0

    for producto in catalogo:
        if producto["stock"] == 0:
            total += 1

    return total


def obtener_precio():
    try:
        precio_ingresado = float(input("Introduce el precio: "))
    except ValueError:
        print("Error: Introduzca un valor numerico")
        return None

    if precio_ingresado >= 0:
        print("Precio válido")
        return precio_ingresado

    print("Precio inválido")
    return None


if __name__ == "__main__":

    productos_agotados = contar_productos_agotados()
    valor = calcular_valor_inventario(catalogo)
    precio = obtener_precio()

    if precio is not None:
        print(f"Precio ingresado: ${precio:.2f}")
    else:
        print("No se pudo obtener un precio válido.")

    print("=== CATÁLOGO COMPLETO ===")
    mostrar_catalogo()

    print("\n=== PRODUCTOS DISPONIBLES ===")
    producto_disponible()

    print("\n=== PRODUCTOS CON STOCK BAJO ===")
    producto_bajo(catalogo, 5)

    print("\n=== VALOR DEL INVENTARIO ===")
    print(f"Inventario: ${valor:.2f}")

    print("\n=== Productos Agotados ===")
    print(f"Productos agotados: {productos_agotados}")

    print("\n=== OPTENER PRECIO ===")
    print(f"precio:{precio}")
