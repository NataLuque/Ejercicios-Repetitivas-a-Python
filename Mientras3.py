ct = int(input("Ingrese la cantidad de terminos a generar: "))
cn = 0
t = 1
while cn < ct - 1:
    print(t, ",")
    t = t + 2
    cn = cn + 1

print(t)