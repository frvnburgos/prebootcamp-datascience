# 1. Carga de Datos

print('1. Carga de Datos\n')

ventas = [{"fecha": "2024-01-01", "producto":"computador", "cantidad":1, "precio":100.95},
{"fecha": "2024-01-10", "producto":"audifonos", "cantidad":2, "precio":12.35},
{"fecha": "2024-03-01", "producto":"mouse inalambrico", "cantidad":3, "precio": 5.25},
{"fecha": "2024-03-01", "producto":"computador", "cantidad":2, "precio": 55.65}]

print(ventas,'\n')

# 2. Cálculo de Ingresos Totales
print('2. Cálculo de Ingresos Totales')

ingresos_totales = 0
for i in ventas:
    ingresos_totales = ingresos_totales + i["cantidad"]*i["precio"]

print("\ningresos totales: ", ingresos_totales, '\n')

# 3. Análisis del Producto Más Vendido
print('3. Análisis del Producto Más Vendido\n')

ventas_por_producto = {}

for i in ventas:
    producto = i["producto"]
    cantidad = i["cantidad"]
    if producto in ventas_por_producto:
        ventas_por_producto[producto] += cantidad
    else:
        ventas_por_producto[producto] = cantidad

producto_mas_vendido = max(ventas_por_producto, key = ventas_por_producto.get)
print("El producto más vendido es ", producto_mas_vendido,' con',ventas_por_producto[producto_mas_vendido],'unidades vendidas\n')


# 4. Promedio de Precio por Producto
print('4. Promedio de Precio por Producto\n')

precios_por_producto = {}

for i in ventas:
    producto = i["producto"]
    precio = i["precio"]
    cantidad = i["cantidad"]
    if producto in precios_por_producto:
        suma_precios, suma_cantidad = precios_por_producto[producto]
    else:
        suma_precios, suma_cantidad = (0,0)
    suma_precios += precio * cantidad
    suma_cantidad += cantidad
    precios_por_producto[producto] = (suma_precios, suma_cantidad)

print(precios_por_producto,'\n')

for i in precios_por_producto:
    precio_promedio = precios_por_producto[i][0] / precios_por_producto[i][1]
    print('producto:',i,', precio promedio:', precio_promedio)

# 5. Ventas por Día
print('\n5. Ventas por Día\n')

ingresos_por_dia = {}

for i in ventas:
    fecha = i["fecha"]
    if fecha in ingresos_por_dia:
        ingresos_totales = ingresos_totales
    else:
        ingresos_totales = 0

    ingresos_totales = ingresos_totales + i["cantidad"]*i["precio"]
    ingresos_por_dia[fecha] = ingresos_totales

print(ingresos_por_dia,'\n')


# 6. Representación de Datos
print('6. Representación de Datos\n')

resumen_ventas = {}

for i in ventas_por_producto:
    cantidad_total = ventas_por_producto[i]
    suma_precios, cantidad_total = precios_por_producto[i]
    precio_promedio = suma_precios / cantidad_total

    ingresos_totales = suma_precios

    resumen_ventas[i] = {
        "cantidad_total":cantidad_total,
        "ingresos_totales": ingresos_totales,
        "precio promedio": precio_promedio
    }

print(resumen_ventas,'\n')