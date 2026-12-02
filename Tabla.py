
cant = int(input("Ingrese la cantidad de numeros: "))

while cant < 0:
	cant = int(input("Ingresa otro numero: "))

for num in range (1, cant, 1):
	print(num, " ", num*num, " ", num + num * num)

    