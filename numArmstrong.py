import math

num = int(input("Ingrese su numero: "))
copianum = num
contadorci = 0
while copianum > 0:
    cifra = copianum % 10
    copianum = math.trunc(copianum/10)
    contadorci = contadorci + 1

sumaci = 0
copianum = num
while copianum > 0:
	cifra = copianum % 10
	copianum = math.trunc(copianum/10)
	sumaci = sumaci + cifra**contadorci

if num == sumaci:
	print(num, "es un numero de Armstrong")
else:
	print(num, "no es un numero de Armstrong")

    