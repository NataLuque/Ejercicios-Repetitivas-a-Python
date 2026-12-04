n = int(input("Ingrese un número positivo: "))

a = 0
b = 1

while a <= n:
    print(a)
    siguiente = a + b
    a = b
    b = siguiente