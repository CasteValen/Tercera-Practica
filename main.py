# =============================================================================
# EJERCICIO 1: Crear módulo utilidades.py y probar función promedio
# =============================================================================
import utilidades

valores = [3, 6, 12, 24, 48, 96]
resultado = utilidades.promedio(valores)
print(f"El promedio de {valores} es {resultado}")

# =============================================================================
# EJERCICIO 2: Recargar módulo con importlib.reload después de modificar
# =============================================================================
import importlib
importlib.reload(utilidades)  # Recarga el módulo sin reiniciar Python

# Probamos la nueva función agregada al módulo
resultadomax = utilidades.maximo(valores)
print(f"El máximo de {valores} es {resultadomax}")

# =============================================================================
# EJERCICIO 3: Importar módulo math con alias y usar funciones
# =============================================================================
import math as m  # Alias 'm' para el módulo math

print("\nCálculos con math:")
for n in valores:
    raiz = m.sqrt(n)    # Raíz cuadrada
    logn = m.log(n)     # Logaritmo natural 
    print(f"n = {n:2d}, raiz({n}) = {raiz:6.3f}, ln({n}) = {logn:6.3f}")

# =============================================================================
# EJERCICIO 4: Variable global y explicación teórica
# =============================================================================
contador = 0  # Variable global

def aumentar():
    global contador  
    contador += 1
    print(f"Contador: {contador}")

# RESPUESTA TEÓRICA EJERCICIO 4:
# ¿Por qué no funciona sin 'global'?
# 
# Sin 'global', cuando Python ve 'contador += 1' dentro de la función:
# 1. Interpreta que 'contador' es una variable LOCAL
# 2. Busca si 'contador' fue asignada localmente (no la encuentra)
# 3. Al intentar leerla antes de asignarla, genera UnboundLocalError
# 
# Con 'global contador', le decimos a Python:
# "usa la variable 'contador' del ámbito GLOBAL, no crees una local"

# Probamos la función
print("\nProbando variable global:")
aumentar()  # Contador: 1
aumentar()  # Contador: 2
aumentar()  # Contador: 3
print(f"Valor final del contador global: {contador}")