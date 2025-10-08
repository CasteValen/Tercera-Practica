# Ejercicio 12 
numeros = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
primos = list(filter(lambda x: x > 1 and all(x % i != 0 for i in range(2, x)), numeros))

print("Primos:", primos)