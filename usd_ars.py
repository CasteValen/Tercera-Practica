precios_usd = [3.5, 12, 100, 4.99, 7.25, 10.0]

tipo_de_cambio = 1450

precios_ars = list(map(lambda x: x * tipo_de_cambio, precios_usd))
print(f"Precios en ARS: ", precios_ars)

suma_mayores_5000 = sum(filter(lambda x: x >= 5000, precios_ars))
print(f"Suma de precios >= 5000: ", suma_mayores_5000)