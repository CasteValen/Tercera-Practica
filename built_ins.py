# Ejercicio 6: Sobrescribir temporalmente print y restaurarlo

# Guardamos la función print original
print_original = print

# Creamos nuestra versión personalizada de print
def mi_print(*args):
    print_original(">>>", *args)

# Sobrescribimos la función print
print = mi_print

# Probamos nuestra nueva función print
print("Hola mundo")
print(2 + 3)

# Restauramos la función print original
print = print_original

# Verificamos que volvió a la normalidad
print("Función print restaurada")