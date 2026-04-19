# 1. Actualizar valores en diccionarios y listas
print("1. Actualizar valores en diccionarios y listas\n")

matriz = [[10,15,20], [3,7,14]]

cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]

ciudades = {
    "México":["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile":["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]

# Cambia el valor de 3 en matriz por 6
print("\n Cambia el valor de 3 en matriz por 6 \n")
matriz[1][0] = 6

print(matriz)

# Cambia el nombre del primer cantante de "Ricky Martin" a "Enrique Martin Morales"
print("\n Cambia el nombre del primer cantante de Ricky Martin a Enrique Martin Morales\n")

cantantes[0]["nombre"] = "Enrique Martin Morales"

print(cantantes)

# En ciudades, cambia "Cancún" por "Monterrey"
print("\n En ciudades, cambia Cancún por Monterrey \n")

ciudades["México"][2]="Monterrey"
print(ciudades)

# En las coordenadas, cambia el valor de "latitud" por 9.9355431
print("\n En las coordenadas, cambia el valor de latitud por 9.9355431 \n")

coordenadas[0]["latitud"] = 9.9355431

print(coordenadas)

# 2. Iterar a través de una lista de diccionarios
print("2. Iterar a través de una lista de diccionarios\n")

cantantes = [
    {"nombre": "Ricky Martin", "pais":"Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais":"República Dominicana"}
]

def iterarDiccionario(lista):
    for i in lista:
        print("nombre - "+i["nombre"]+", pais - "+i["pais"])

iterarDiccionario(cantantes)


# 3. Obtener valores de una lista de diccionarios
print("3. Obtener valores de una lista de diccionarios\n")

def iterarDiccionario2(llave, lista):
    for i in lista:
        print(i[llave])

iterarDiccionario2("nombre",cantantes)
print("-------------------------------------")
iterarDiccionario2("pais",cantantes)


# 4. Iterar a través de un diccionario con valores de lista
print("4. Iterar a través de un diccionario con valores de lista\n")

costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}



def imprimirInformacion(diccionario):
    for i in diccionario:
        largo_lista = len(diccionario[i])
        print(largo_lista, i.upper())
        for j in range(0,largo_lista):
            print(diccionario[i][j])

imprimirInformacion(costa_rica)