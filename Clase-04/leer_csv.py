import csv

with open("Clase-04/catalogo.csv", "r", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)
    productos_validos = []
    productos_rechazados = []

    for producto in lector:
        precio = producto["precio"].strip()
        stock = producto["stock"].strip()
        try:
            precio_num = float(precio)
            stock_num = int(stock)
            if precio_num < 0 or stock_num < 0:
                raise ValueError("El precio o stock no puede ser negativo")
            producto["precio"] = precio_num
            producto["stock"] = stock_num
            productos_validos.append(producto)
            print(producto)
        except ValueError as error:
            nombre = producto.get("nombre", "desconocido")
            productos_rechazados.append(producto)
            print(f"ERROR: Datos inválidos en el producto {nombre}.")
    print(f"PRODUCTOS VALIDOS {len(productos_validos)}")
    print(f"PRODUCTOS RECHAZADOS {len(productos_rechazados)}")

    #   print(type(producto["precio"]))  # <class 'float'>
    #   print(type(producto["stock"]))   # <class 'int'>
