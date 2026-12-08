with open("mediciones_viga.txt", "w", encoding="utf-8") as f:
    f.write("id_sensor\tposicion_m\tdeformacion_mm\n")
    f.write("S-01\t1.25\t0.042\n")
    f.write("\n")
    f.write("S-02\t2.50\t0.088\n")

total_registros = 0
suma_deformaciones = 0.0

with open("mediciones_viga.txt", "r", encoding="utf-8") as stream_archivo:
    # TODO 1: Consume la primera línea de cabecera usando readline() y limpia su salto de línea
    cabecera = stream_archivo.readline().strip()

    for linea in stream_archivo:
        linea_limpia = linea.strip()
        # TODO 2: Implementa el patrón guardián para saltar a la siguiente iteración si linea_limpia está vacía
        if not linea_limpia:
            continue
        partes = linea_limpia.split("\t")
        suma_deformaciones += float(partes[2])
        total_registros += 1

promedio_def = suma_deformaciones / total_registros if total_registros > 0 else 0.0
print(f"Cabecera: {cabecera}")
print(f"Registros: {total_registros} | Media: {promedio_def:.4f} mm")