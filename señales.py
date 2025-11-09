import numpy as np

def generar_senal(fs):
    t = np.linspace(0, 1, fs)
    # Señal con 50 Hz, 200 Hz y ruido blanco
    x = np.sin(2*np.pi*50*t) + 0.5*np.sin(2*np.pi*200*t) + 0.3*np.random.randn(len(t))
    return t, x
