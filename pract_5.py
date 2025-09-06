"""Cálculo de los salarios mensuales de los empleados de una empresa, sabiendo
que éstos se calculan en base a las horas semanales trabajadas y de acuerdo a un
precio especificado por horas. Si se pasan de cuarenta horas semanales, las horas
extraordinarias se pagarán a razón de 1,5 veces la hora ordinaria"""


horas_trabajadas = int(input("Ingrese la cantidad de horas trabajadadas:"))
precio_hora = float(input("Ingrese el valor de cada hora:"))

if horas_trabajadas>40:
        sueldo = (horas_trabajadas-40)*(precio_hora*1.5) + (40*precio_hora)

else:
        sueldo = (horas_trabajadas*precio_hora)

print("El sueldo mensual a cobrar es:", sueldo*4)                
