def inspeccionar_y_exportar_muestra(
    ruta_origen: str,
    ruta_resumen: str,
    max_lineas: int = 3,
) -> list[str]:
    """Lee hasta max_lineas con readline() y exporta muestra numerada."""
    # COMPLETE SU IMPLEMENTACION AQUI
    muestra = [] #inicio de lista.
    with open(ruta_origen, "r", encoding="utf-8") as f:
        for ii in range(max_lineas):
            linea = f.readline()
            if not linea:
                break
            muestra.append(linea.rstrip("\r\n"))
    with open(ruta_resumen, "w", encoding="utf-8") as f_escritura:
        f_escritura.write(f"=== MUESTRA DE VERIFICACION ===\n")
        for idx, contenido in enumerate(muestra, start=1):
            f_escritura.write(f'{idx}: {contenido}\n')
    return muestra
