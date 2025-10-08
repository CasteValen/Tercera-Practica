# Ejercicio 14
def crear_contador():
    contador = 0
    def contar():
        contador += 1
        return contador
    return contar

contador1 = crear_contador()
print(contador1())  