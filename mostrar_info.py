# Ejercicio 8
def mostrar_info(**kwargs):
    for clave, valor in kwargs.items():
        print(f"{clave} = {valor}")

mostrar_info(nombre="Valentino", edad=23, ciudad="La Plata")
