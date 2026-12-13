import csv
import json


def leer_catalogo(ruta_archivo):
    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))


def procesar_catalogo(catalogo):
    productos_validos = []
    productos_rechazados = []

    for producto in catalogo:
        try:
            precio = producto["precio"].strip()
            stock = producto["stock"].strip()
            precio_num = float(precio)
            stock_num = int(stock)

            if precio_num < 0 or stock_num < 0:
                raise ValueError("El precio o stock no puede ser negativo")

            producto["precio"] = precio_num
            producto["stock"] = stock_num
            productos_validos.append(producto)
        except (KeyError, ValueError):
            nombre = producto.get("nombre", "desconocido")
            productos_rechazados.append(producto)
            print(f"ERROR: Datos inválidos en el producto {nombre}.")

    return productos_validos, productos_rechazados


def guardar_json(datos, ruta_archivo):
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)


def generar_reporte(productos_validos, productos_rechazados):
    total_productos = len(productos_validos) + len(productos_rechazados)
    cantidad_validos = len(productos_validos)
    cantidad_rechazados = len(productos_rechazados)
    porcentaje_aceptacion = (
        cantidad_validos / total_productos * 100 if total_productos else 0
    )
    porcentaje_rechazo = (
        cantidad_rechazados / total_productos * 100 if total_productos else 0
    )
    valor_inventario = sum(
        producto["precio"] * producto["stock"] for producto in productos_validos
    )

    return {
        "total_productos": total_productos,
        "productos_validos": cantidad_validos,
        "productos_rechazados": cantidad_rechazados,
        "porcentaje_aceptacion": round(porcentaje_aceptacion, 2),
        "porcentaje_rechazo": round(porcentaje_rechazo, 2),
        "valor_inventario": valor_inventario,
    }


if __name__ == "__main__":
    catalogo_leido = leer_catalogo("Clase-05/data/catalogo.csv")

    validos, rechazados = procesar_catalogo(catalogo_leido)
    reporte = generar_reporte(validos, rechazados)

    print(f"Productos leídos: {len(catalogo_leido)}")

    print(f"Productos válidos: {len(validos)}")
    print(f"Productos rechazados: {len(rechazados)}")
    print(f"Aceptación: {reporte['porcentaje_aceptacion']:.2f}%")
    print(f"Rechazo: {reporte['porcentaje_rechazo']:.2f}%")
    print(f"Valor del inventario: ${reporte['valor_inventario']:.2f}")

    guardar_json(validos, "Clase-05/output/validos.json")
    guardar_json(rechazados, "Clase-05/output/rechazados.json")
    guardar_json(reporte, "Clase-05/output/reporte.json")
