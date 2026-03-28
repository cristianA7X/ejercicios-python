"""
Ejercicio 1 Sumar tres variables
En un script de Python, crear tres variables nombradas a, b y c con valores numéricos
cualesquiera; una cuarta llamada resultado que sea la suma de las primeras tres, y por 
último imprimir en pantalla cada una de ellas. Antes de mostrar el valor de cada variable, 
indicar su nombre en una línea anterior.
"""
a = int(input("Ingrese el valor de a: "))
b = int(input("Ingrese el valor de b: "))
c = int(input("Ingrese el valor de c: "))

resultado = a + b + c
print("")
print(f"El resultado es {resultado}")