import numpy as np
from señales import generar_senal
from filtros import aplicar_filtros
from graficas import graficar_senales, graficar_respuesta

# Parámetros base
fs = 1000  # frecuencia de muestreo
t, x = generar_senal(fs)

# Aplicar filtros
resultados = aplicar_filtros(x, fs)

# Graficar resultados
graficar_senales(t, x, resultados)
graficar_respuesta(fs, resultados)

