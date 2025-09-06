"""Escribir un programa que pregunte al usuario una cantidad de dinero ($) a
invertir, el interés anual y el número de años, y muestre por pantalla el capital
obtenido en la inversión cada año que dura la inversión. Nota: el valor inicial de
cada año depende del capital + interés obtenido en el año anterior"""

dinero = int(input("Ingresa la cantidad de dinero a invertir:"))

interes_anual = int(input("Ingresa el interes anual que se le pagara:")) /100


anios = int(input("Ingrese por cuantos años desea invertir el dinero:"))


for total in range(anios):
    dinero = dinero + (dinero * interes_anual)
    print("Año", total + 1, "- Capital acumulado:", round(dinero, 2))

print("El total ganado al final de la inversión es:", round(dinero, 2))  