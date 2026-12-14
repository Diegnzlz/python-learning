import pandas as pd
import json


def leer_catalogo(ruta_archivo):
    catalogo = pd.read_csv(ruta_archivo)
    return catalogo


def procesar_catalogo(catalogo):
    precios = catalogo["precio"]
    precios_numericos = pd.to_numeric(precios, errors="coerce")
    stock = catalogo["stock"]
    stock_numericos = pd.to_numeric(stock, errors="coerce")
    stock_valido = (stock_numericos >= 0) & (stock_numericos.notna())
    precios_validos = (precios_numericos >= 0) & (precios_numericos.notna())
    precio_stock_positivo = stock_valido & precios_validos
    validos = catalogo[precio_stock_positivo].copy()
    rechazados = catalogo[~precio_stock_positivo].copy()
    validos["precio"] = precios_numericos[precio_stock_positivo]
    validos["stock"] = stock_numericos[precio_stock_positivo]
    return validos, rechazados


def generar_reporte(validos, rechazados):
    productos_validos = len(validos)
    productos_rechazados = len(rechazados)
    total_productos = productos_validos + productos_rechazados
    porcentaje_aceptacion = (
        productos_validos / total_productos * 100 if total_productos else 0)
    porcentaje_rechazo = (productos_rechazados /
                          total_productos * 100 if total_productos else 0)
    valor_inventario = (
        validos["precio"] * validos["stock"]).sum() if not validos.empty else 0.0
    reporte = {
        "total_productos": total_productos,
        "productos_validos": productos_validos,
        "productos_rechazados": productos_rechazados,
        "porcentaje_aceptacion": round(porcentaje_aceptacion, 2),
        "porcentaje_rechazo": round(porcentaje_rechazo, 2),
        "valor_inventario": round(float(valor_inventario), 2)
    }
    return reporte


def guardar_json(datos, ruta_archivo):
    datos.to_json(
        ruta_archivo,
        orient="records",
        indent=4,
        force_ascii=False
    )


def guardar_reporte(reporte, ruta_archivo):
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        json.dump(reporte, archivo, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    catalogo_leido = leer_catalogo("Clase-06/examen/catalogo_examen.csv")
    validos, rechazados = procesar_catalogo(catalogo_leido)
    reporte = generar_reporte(validos, rechazados)

    guardar_reporte(reporte, "Clase-06/examen/output/reporte.json")
    guardar_json(validos, "Clase-06/examen/output/validos.json")
    guardar_json(rechazados, "Clase-06/examen/output/rechazados.json")
