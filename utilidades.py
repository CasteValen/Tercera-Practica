# Ejercicio 1
def promedio(lista):
    if not lista:
        return 0
    return sum(lista) / len(lista)

# Ejercicio 2  
def maximo(lista):
    if not lista:
        return None
    return max(lista)