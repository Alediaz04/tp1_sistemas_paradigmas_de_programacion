#Se ha establecido un programa para estimular a los alumnos, el cual consiste en
#lo siguiente: si el promedio global obtenido por un alumno en el último periodo
#es mayor o igual que 4, se le hará un descuento del 30% sobre la matrícula y no
#se le cobrará IVA; si el promedio obtenido es menor que 4 deberá pagar la
#matrícula completa, la cual debe incluir el 10% de IVA. Hacer un algoritmo que
#calcule el valor a pagar si se conocen las notas finales de las 6 materias que
#cursaron.
print("LOS VALORES INGRESADOS DEBEN ESTAR ENTRE 1 Y 10")

nota_1 = int(input("Ingrese la nota final de la primer materia: \n "))

nota_2 = int(input("Ingrese la nota final de la segunda materia: \n "))

nota_3 = int(input("Ingrese la nota final de la tercer materia: \n "))

nota_4 = int(input("Ingrese la nota final de la cuarta materia: \n "))

nota_5 = int(input("Ingresa la nota final de la quinta materia: \n "))
                   
nota_6 = int(input("Ingresa la nota final de la sexta materia: \n "))
promedio = (nota_1 + nota_2 + nota_3 + nota_4 + nota_5 + nota_6) / 6

print("Tu promedio es de: ",promedio)

valor_matricula = int(input("Ingrese el valor de la matricula total: \n "))
iva = 1.10

if promedio >= 4 and promedio <=10:
    valor_matricula = valor_matricula - (valor_matricula*30/100) 
    print("El valor de matricula a pagar es: ", valor_matricula)

elif promedio < 4:
    valor_matricula = int(valor_matricula * iva) 
    print("El valor de la matricula a pagar es: ", valor_matricula)

else:
    print("Por favor ingrese datos reales")    



