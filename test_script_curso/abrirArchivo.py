total_registros = 0
with open("linkYoutube.txt", "r", encoding="utf-8") as archivo:
    for linea in archivo:
        total_registros += 1
        if not linea.strip(): #no cuenta las líneas vacias o sin datos
            continue
        print(linea.strip())
print(f"Total de registros: {total_registros}")

