n = int(input("Ingrese un número entero mayor que 1: "))

primo = True

for i in range(2, n):
    if n % i == 0:
        primo = False
        break

if primo == True:
    print("El número es primo")
else:
    print("El número no es primo")

    