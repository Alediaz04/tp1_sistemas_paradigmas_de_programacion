#Leer una secuencia de números y determinar el mayor de los pares leídos.
#PD: podría ingresar números hasta que el usuario ingrese un negativo o cero.

par = None

while True:
    num = int(input("Ingrese un número(Ingrese un numero negativo o 0 para terminar)"))

    if num <= 0:
        break
   
    if num % 2 == 0:
        if par is None or num > par:
            par = num


            if par is None:
                print("No ingresaste numeros pares")

            else:
                print("El numero par más alto es:", par )
