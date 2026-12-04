n = int(input("Ingrese un número entero: "))

r = 0

while n > 0:
    digito = n % 10
    r = r * 10 + digito
    n = n // 10

print("El número invertido es:", r)