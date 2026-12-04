n = int(input("Ingrese un número entero positivo: "))

suma = 0

for i in range(1, n + 1):
    suma = suma + (1 / i)

print("El resultado de la serie es:", suma)