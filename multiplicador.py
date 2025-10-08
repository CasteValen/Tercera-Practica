# Ejercicio 13
def multiplicador(n):
    return lambda x: x * n

duplicar = multiplicador(2)
triplicar = multiplicador(3)

numero = 5
print(f"El doble de {numero} es {duplicar(numero)}")
print(f"El triple de {numero} es {triplicar(numero)}")

numero = 10
print(f"El doble de {numero} es {duplicar(numero)}")
print(f"El triple de {numero} es {triplicar(numero)}")