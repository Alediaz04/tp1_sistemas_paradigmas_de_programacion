# Elabore un programa que sume números ingresados por el usuario y que su
# ejecución finalice cuando la suma de los números sea mayor a 50 o bien cuando
# la cantidad de números ingresados sea mayor a 10. Cuando se cumple alguna de
# # las condiciones de finalización, se debe mostrar la suma de todos los números.

suma = 0
contador = 0

while suma <= 50 and contador < 10:
    num = int(input("Ingresa un número: "))
    suma += num
    contador += 1

print("La suma total es:", suma)