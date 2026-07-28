import numpy as np
import scipy.signal as signal
import matplotlib.pyplot as plt

# ==========================================
# 1. DEFINICIÓN DE LA SEÑAL DE ENTRADA
# ==========================================

# Parámetros de muestreo
fs = 1000  # Frecuencia de muestreo (1000 Hz)
t = np.arange(0, 1.0, 1/fs)  # Vector de tiempo (1 segundo)

# Creación de una señal compuesta por tres frecuencias distintas
f1, f2, f3 = 5, 50, 250  # Frecuencias en Hz (Baja, Media, Alta)
senal_pura = np.sin(2 * np.pi * f1 * t) + np.sin(2 * np.pi * f2 * t) + np.sin(2 * np.pi * f3 * t)

# Adición de ruido blanco gaussiano para simular una señal real contaminada
np.random.seed(42)  # Semilla fija para reproducibilidad
ruido = np.random.normal(0, 0.5, size=len(t))
senal_contaminada = senal_pura + ruido

# Visualización de la señal original y contaminada
plt.figure(figsize=(12, 4))
plt.plot(t, senal_contaminada, label="Señal con Ruido", color='gray', alpha=0.7)
plt.plot(t, senal_pura, label="Señal Pura (Ideal)", color='black', linewidth=1.5)
plt.title("1. Señal de Entrada Antes del Filtrado")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")
plt.legend()
plt.grid(True)
plt.show()


# ==========================================
# 2. FILTRO PASA-BAJAS (IIR - Butterworth)
# ==========================================
# Objetivo: Dejar pasar los 5 Hz y eliminar las frecuencias altas (50 Hz, 250 Hz) y el ruido.

# Diseño del filtro
fc_bajas = 15  # Frecuencia de corte (15 Hz)
orden_iir = 4  # Orden del filtro
# Coeficientes del filtro (Numerador 'b' y Denominador 'a')
b_low, a_low = signal.butter(orden_iir, fc_bajas, btype='low', fs=fs)

# Aplicación del filtro
# Se usa 'filtfilt' en lugar de 'lfilter' para aplicar filtrado de fase cero (evita desfases térmicos)
senal_filtrada_low = signal.filtfilt(b_low, a_low, senal_contaminada)

# Visualización
plt.figure(figsize=(12, 4))
plt.plot(t, senal_contaminada, color='gray', alpha=0.5, label='Entrada')
plt.plot(t, senal_filtrada_low, color='blue', linewidth=2, label='Salida Pasa-Bajas (<15 Hz)')
plt.title("2. Efecto del Filtro Pasa-Bajas (IIR Butterworth)")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")
plt.legend()
plt.grid(True)
plt.show()


# ==========================================
# 3. FILTRO PASA-ALTAS (IIR - Butterworth)
# ==========================================
# Objetivo: Aislar la componente de alta frecuencia (250 Hz), eliminando los 5 Hz y 50 Hz.

# Diseño del filtro
fc_altas = 150  # Frecuencia de corte (150 Hz)
b_high, a_high = signal.butter(orden_iir, fc_altas, btype='high', fs=fs)

# Aplicación del filtro
senal_filtrada_high = signal.filtfilt(b_high, a_high, senal_contaminada)

# Visualización
plt.figure(figsize=(12, 4))
plt.plot(t, senal_contaminada, color='gray', alpha=0.5, label='Entrada')
plt.plot(t, senal_filtrada_high, color='red', linewidth=2, label='Salida Pasa-Altas (>150 Hz)')
plt.title("3. Efecto del Filtro Pasa-Altas (IIR Butterworth)")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")
plt.legend()
plt.grid(True)
plt.show()


# ==========================================
# 4. FILTRO PASA-BANDAS (FIR con Ventana Hamming)
# ==========================================
# Objetivo: Aislar únicamente la frecuencia media (50 Hz), eliminando los 5 Hz y 250 Hz.

# Diseño del filtro FIR
num_taps = 101  # Número de coeficientes (debe ser impar para mejor simetría)
f_corte_inf = 35  # Frecuencia de corte inferior (35 Hz)
f_corte_sup = 65  # Frecuencia de corte superior (65 Hz)

# Coeficientes FIR utilizando el método de ventana de Hamming
# Nota: Las frecuencias de corte se normalizan dividiéndolas por la frecuencia de Nyquist (fs/2)
f_nyquist = fs / 2
b_band = signal.firwin(num_taps, [f_corte_inf/f_nyquist, f_corte_sup/f_nyquist], pass_zero='bandpass', window='hamming')

# Aplicación del filtro
# Para filtros FIR, filtfilt también funciona excelentemente asegurando fase cero
senal_filtrada_band = signal.filtfilt(b_band, [1.0], senal_contaminada)

# Visualización
plt.figure(figsize=(12, 4))
plt.plot(t, senal_contaminada, color='gray', alpha=0.5, label='Entrada')
plt.plot(t, senal_filtrada_band, color='green', linewidth=2, label='Salida Pasa-Bandas (35-65 Hz)')
plt.title("4. Efecto del Filtro Pasa-Bandas (FIR Ventana Hamming)")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")
plt.legend()
plt.grid(True)
plt.show()
