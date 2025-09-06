#Realiza el programa necesario para determinar cuáles son los múltiplos de 5
#comprendidos entre 1 y N, donde N se ingresa por teclado (controlar que N
#contenga un valor positivo mayor o igual a 5).

n = int(input("Introduce un numero mayor o igual a 5: "))

if n >= 5<n:
    print("multiplos de 5 entre 1 y ",n)
    for i in range(5, n+1 ,5):
        print(i, end=" ")
else:
    print ("El numero es menor a 5 ")
