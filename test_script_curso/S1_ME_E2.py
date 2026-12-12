def calcular_promedio_streaming(ruta_datos: str) -> dict:
    """Procesa un archivo tabular por streaming O(1) omitiendo líneas vacías."""
    # COMPLETE SU IMPLEMENTACION AQUI
    suma_partes = 0 # inicio de diccionario.
    total = 0 # inicio del contador.
    with open(ruta_datos, "r", encoding="utf-8") as f:
        cabecera = f.readline().strip()
        for linea in f:
            linea_limpia = linea.strip()
            # print(linea_limpia)
            if not linea_limpia:
                continue
            partes = linea_limpia.split("\t")
            suma_partes += float(partes[2])
            total += 1
        promedio = suma_partes / total if total > 0 else 0.0
        diccionario_final = {"cabecera":cabecera, "registros":total,"promedio_mm":promedio}
    return diccionario_final

diccionario = calcular_promedio_streaming("texto_S1_E3.txt")
print(diccionario)
