n = int(input("Ingrese un número entero: "))

for i in range(n, -1, -1):
    print(i)

    if i % 7 == 0 and i != 0:
        print("¡ALERTA! Es múltiplo de 7")