seguir = "S"
votosAndroid = 0
votosiOS = 0

while seguir == "S" or seguir == "s":
    codigo = input("Ingrese el codigo del estudiante: ")
    print("PLATAFORMAS DISPONIBLES")
    print("[A] Android")
    print("[i] OS")
    voto = input("Elija su opcion: ")
    if voto == "A" or voto == "a":
        votosAndroid = votosAndroid + 1
    elif voto == "I" or voto == "i":
        votosiOS = votosiOS + 1
    else:
        print("La opcion no es valida")
    print("Desea realizar un nuevo voto [S] [N]?: ")
    seguir = input()

print("Votos por Android:", votosAndroid)
print("Votos por iOS:", votosiOS)

if votosAndroid > votosiOS:
    print("Android gano")
else:
    if votosAndroid < votosiOS:
        print("iOS gano")
    else:
        print("Hay empate")
        