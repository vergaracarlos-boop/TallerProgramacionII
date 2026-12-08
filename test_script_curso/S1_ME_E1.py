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