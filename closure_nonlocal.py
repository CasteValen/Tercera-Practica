# Ejercicio 15
def crear_contador():
    contador = 0
    def contar():
        nonlocal contador
        contador += 1
        return contador
    return contar

contador1 = crear_contador()
print(contador1())  # 1
print(contador1())  # 2
print(contador1())  # 3