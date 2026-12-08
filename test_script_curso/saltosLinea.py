linea_cruda = "   hola\tchanchito\tfeliz\t07_12_2026  \n"
salida_strip = linea_cruda.strip()
salida_rstrip = linea_cruda.rstrip()
salida_strip_mod = salida_strip.split("\t")
print("Salida strip:", salida_strip)
print("Salida rstrip:", salida_rstrip)
print("Salida strip modificado:", salida_strip_mod)
