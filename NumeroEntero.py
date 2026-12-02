import math

num = int(input("Ingrese el numero entero del sistema decimal: "))
copianum = num
residuo = 0
acum = 0
conn = 0
if num > 0:
    while copianum > 0:
        residuo = copianum % 10
        print("El residuo es ", residuo)
        copianum = math.trunc(copianum / 10)
        print("Ahora copia num vale ", copianum)
        acum = acum + residuo 
        print("La suma de las cifras es ", acum)
        conn = conn + 1
        print("El numero de digitos es ", conn)
else:
    print("No es un numero Positivo")

print("Del numero: ", num)
print("El numero de cifras es: ", conn)
print("La suma de sus cifras es: ", acum)