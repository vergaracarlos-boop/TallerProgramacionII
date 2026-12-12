# Solución Ejericicio 1
def registrar_lote_sensores(
    ruta_archivo: str,
    lecturas: list[str],
    reiniciar: bool = False,
) -> int:
    """Inicializa ('w') o anexa ('a') registros de sensores en texto plano."""
    # 1. Defina el modo ('w' si reiniciar es True, 'a' en caso contrario)
    modo = "w" if reiniciar else "a"  # COMPLETE ESTA LINEA
    escritos = 0
    # 2. Abra ruta_archivo con with open(..., encoding="utf-8")
    with open(ruta_archivo, modo, encoding="utf-8") as f:
    # 3. Si reiniciar es True, escriba "id_sensor\ttemp_c\n"
    # 4. Itere lecturas, limpie saltos finales con .rstrip("\r\n") y escriba con \n
        if reiniciar:
            f.write("id_sensor\ttemp_c\n")
            print("ingresa al if")
        for lectura in lecturas:
            f.write(lectura.rstrip("\r\n") + "\n")
            escritos += 1
      #      MElinea.rstrip("\r\n")   # REEMPLACE POR SU IMPLEMENTACION

    return escritos

registrar_lote_sensores("sensores.txt", ["S-01\t4.5", "S-02\t5.0\n"], reiniciar=True)
registrar_lote_sensores("sensores.txt", ["S-01\t4.5", "S-02\t5.0\n"], reiniciar=False)

# Solución Ejercicio 2

def generar_y_resumir_log(
    ruta_log: str,
    mediciones: list[float],
) -> dict:
    """Guarda mediciones numéricas y resume líneas usando seek(0)."""
    with open(ruta_log, "w", encoding="utf-8") as archivo:
        for valor in mediciones:
            archivo.write(f'{valor:.2f}\n')

    with open(ruta_log, "r", encoding="utf-8") as f_lectura:
        texto = f_lectura.read()
        f_lectura.seek(0)
        lineas = f_lectura.readlines()

    return {"total_lineas": len(lineas), "texto": texto}

# Solución Ejercicio 3

