ce = int(input("La cantidad de estudiantes es: "))
apro = 0
repro = 0
conte = 0 
suma = 0
while conte < ce:
    nota = float(input("Ingrese la nota: "))
    if nota >= 3.0:
        apro += 1
    else:
        repro += 1
    suma = suma + nota
    conte += 1

promedio = suma/ce
print("La cantidad de estudiantes aprobados son: ", apro)
print("La cantidad de estudiantes reprobados son: ", repro)
print("El promedio de notas es: ", promedio)
