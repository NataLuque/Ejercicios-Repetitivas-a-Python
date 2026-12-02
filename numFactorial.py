num = int(input("Ingrese el numero para el factorial: "))
if num < 0:
	print("No se puede calcular el factorial")
else:
	fac = 1
	infe = 1
	while True:
		fac = fac * infe
		infe = infe + 1
		if infe > num:
			break
	print("Factorial de ", num, " es: ", fac)

