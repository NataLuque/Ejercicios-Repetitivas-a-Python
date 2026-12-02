'''
for i in range(5):
    print(i)
    break

cadena = "Python"
for letra in cadena:
    if letra == 'h':
        print("Se encontro la h")
        break
    print(letra) 
'''
'''
x = 5
while True:
    x -= 1
    print(x)
    if x == 0:
        break
        print("Fin del buble")
'''
'''
for i in range (0,4):
    for j in range (0,4):
        break
    print(i, j)

cadena = 'Python'
for letra in cadena:
    if letra == 'P':
        continue
    print(letra)
'''
x = 5
while x > 0:
    x -= 1
    if x == 3:
        continue
    print(x)
    