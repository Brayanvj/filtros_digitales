from scipy.signal import butter, firwin, filtfilt

def butter_filter(cutoff, fs, tipo, orden=4):
    nyq = fs / 2
    normal_cutoff = cutoff / nyq
    b, a = butter(orden, normal_cutoff, btype=tipo, analog=False)
    return b, a

def fir_filter(cutoff, fs, tipo, numtaps=101):
    nyq = fs / 2
    if tipo == 'bandpass':
        cutoff = [c/nyq for c in cutoff]
    else:
        cutoff = cutoff / nyq
    return firwin(numtaps, cutoff, pass_zero=(tipo=='lowpass'))

def aplicar_filtros(x, fs):
    from scipy.signal import freqz
    resultados = {}

    # Bajos
    b_lp, a_lp = butter_filter(100, fs, 'low')
    y_lp = filtfilt(b_lp, a_lp, x)  
    resultados['pasa_bajos'] = (b_lp, a_lp, y_lp)

    # Altos
    b_hp, a_hp = butter_filter(100, fs, 'high')
    y_hp = filtfilt(b_hp, a_hp, x)
    resultados['pasa_altos'] = (b_hp, a_hp, y_hp)

    # Pasa banda
    b_bp = fir_filter([40, 150], fs, 'bandpass')
    y_bp = filtfilt(b_bp, [1.0], x)
    resultados['pasa_banda'] = (b_bp, [1.0], y_bp)

    return resultados
