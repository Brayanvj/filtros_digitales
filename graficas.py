import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import freqz

def graficar_senales(t, original, resultados):
    plt.figure(figsize=(12, 8))
    plt.subplot(4, 1, 1)
    plt.title("Señal original con ruido")
    plt.plot(t, original, label="Original")

    i = 2
    for tipo, (_, _, y) in resultados.items():
        plt.subplot(4, 1, i)
        plt.title(f"Señal filtrada ({tipo.replace('_', ' ').title()})")
        plt.plot(t, y)
        i += 1

    plt.tight_layout()
    plt.show()

def graficar_respuesta(fs, resultados):
    plt.figure(figsize=(10, 6))
    for tipo, (b, a, _) in resultados.items():
        w, h = freqz(b, a)
        plt.plot((fs * 0.5 / np.pi) * w, abs(h), label=tipo.replace('_', ' ').title())

    plt.title("Respuesta en frecuencia de los filtros")
    plt.xlabel("Frecuencia [Hz]")
    plt.ylabel("Ganancia")
    plt.legend()
    plt.grid()
    plt.show()
