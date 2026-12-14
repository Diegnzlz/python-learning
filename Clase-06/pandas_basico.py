import pandas as pd

catalogo = pd.read_csv("Clase-06/data/catalogo.csv")

# print("\n=== PRIMERAS FILAS ===")
# print(catalogo.head())

# print("\n=== ÚLTIMAS FILAS ===")
# print(catalogo.tail())

# print("\n=== DIMENSIONES ===")
# print(catalogo.shape)

# print("\n=== COLUMNAS ===")
# print(catalogo.columns)

# print("\n=== TIPOS DE DATOS ===")
# print(catalogo.dtypes)

# print("\n=== INFORMACIÓN GENERAL ===")
# catalogo.info()


#  Mostrar la cantidad de valores nulos por columna.
# print(catalogo.isna().sum())
# #  Mostrar únicamente la columna precio.
# precios = catalogo["precio"]
# print(precios)
# # Mostrar el tipo de objeto de esa columna.
# print(type(precios))
# #  Calcular la cantidad de valores nulos exclusivamente en precio.
# print(precios.isna().sum())
# # Calcular el porcentaje de valores faltantes en precio.
# print(f"{precios.isna().sum() / len(precios) * 100:.2f}%")

# Sin modificar todavía el DataFrame original, escribe el código necesario para:
# # # 1. Convertir la columna precio a valores numéricos.
precios = catalogo["precio"]
precios_numericos = pd.to_numeric(precios, errors="coerce")
# # # # 2. Convertir la columna stock a valores numéricos.
stock = catalogo["stock"]
stock_numericos = pd.to_numeric(stock, errors="coerce")
# # 3. Mostrar ambas Series convertidas.
# print(precios_numericos)
# print(stock_numericos)
# # 4. Mostrar sus tipos de datos utilizando .dtype.
# print(precios_numericos.dtype)
# print(stock_numericos.dtype)
# # 5. Contar los valores nulos de ambas Series después de la conversión.
# print(precios_numericos.isna().sum())
# print(stock_numericos.isna().sum())
# # 6. Calcular cuántos valores nulos nuevos aparecieron en precio como consecuencia de la conversión.
# print(precios_numericos.isna().sum()-precios.isna().sum())
# print(stock_numericos.isna().sum()-stock.isna().sum())

# Utilizando las variables que ya tienes en pandas_basico.py, escribe el código necesario para:
# 1. Mostrar los productos con stock mayor que cero.
mascara1 = stock_numericos > 0
productos1 = catalogo[mascara1]
print(f"Productos con stock:\n{productos1}")
# 2. Mostrar los productos agotados.
mascara2 = stock_numericos == 0
productos2 = catalogo[mascara2]
print(f"Productos agotados:\n{productos2}")
# 3. Mostrar los productos con precio negativo.
mascara3 = precios_numericos < 0
productos3 = catalogo[mascara3]
print(f"Precios negativos:\n{productos3}")
# 4. Mostrar los productos cuyo precio numérico sea nulo.
mascara4 = precios_numericos.isna()
productos4 = catalogo[mascara4]
print(f"Precios nulo:\n{productos4}")
# 5. Mostrar los productos con precio válido: no nulo y mayor o igual a cero.
mascara5 = (precios_numericos >= 0) & (precios_numericos.notna())
productos5 = catalogo[mascara5]
print(f"Precios correctos:\n{productos5}")
# 6. Combinar las condiciones de precio y stock para obtener todos los productos válidos.
stock_valido = stock_numericos >= 0
precio_stock_positivo = stock_valido & mascara5
productos6 = catalogo[precio_stock_positivo]
print(f"stock real:\n{productos6}")
# 7. Obtener todos los productos rechazados utilizando la negación de la máscara anterior.
precio_stock_negativo = ~precio_stock_positivo
productos7 = catalogo[precio_stock_negativo]
print(f"stock dañado:\n{productos7}")
