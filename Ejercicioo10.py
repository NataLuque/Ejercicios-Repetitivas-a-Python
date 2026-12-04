n = int(input("Ingrese el primer número: "))
m = int(input("Ingrese el segundo número: "))

encontrado = False

for i in range(n, m + 1):
    if i % 9 == 0:
        print("El primer múltiplo de 9 es:", i)
        encontrado = True
        break

if encontrado == False:
    print("No existe ningún múltiplo de 9 en el rango")
    