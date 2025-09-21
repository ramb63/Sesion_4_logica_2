#Recorrido de listas
#crear, recorrer y modificar listas
#cadenas como listas
#patrones clasicos y algoritmos de orden

#Que es una lista (arreglos, arrays)

edades = [15, 18, 12, 21]
print(edades[0])
edades[3] = 19
print(edades) 
print(edades)
print(len(edades))

#recorriendo y acumulado valores numericos.
edades = [12, 15, 18, 21, 19]
suma = 0
for i in range (len(edades)):
    suma = suma + edades[i]
print(f"promedio: {suma/len(edades)}")

#agregar datos con un input (sabiendo cuantas posiciones vamos a guardar)
n  = 5
datos = []
for _ in range(n):
    x = int(input("Ingrese un numero: "))
    datos.append(x)
    print(datos)
print(f"lista final: {datos}")
print(datos[-1])

