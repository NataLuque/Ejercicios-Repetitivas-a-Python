
cant = int(input("Ingrese la cantidad de terminos a generar: "))

conn = 0
termino = 1
while conn < cant - 1:
	print(termino, ", ")
	termino = termino + 2
	conn = conn + 1
print(termino)