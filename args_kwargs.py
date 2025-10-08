# Ejercicio 9
def mostrar_ambos(*args, **kwargs):
    print("Argumentos posicionales (*args):", args)
    print("Argumentos con nombre (**kwargs):", kwargs)

# Ejemplos de uso
mostrar_ambos(1, 2, 3, nombre="Dalmiro", edad=20)
mostrar_ambos("a", "b", ciudad="La Plata", pais="Argentina")