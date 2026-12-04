suma = 0

while True:
    num = int(input("Ingrese un número (0 para terminar): "))

    if num == 0:
        break

    if num < 0:
        continue

    suma = suma + num

print("La suma total de los positivos es:", suma)