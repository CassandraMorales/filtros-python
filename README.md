# Implementación y Evaluación de Filtros Digitales en Python

Este proyecto implementa y evalúa el rendimiento de diferentes tipos de filtros digitales (**Pasa-bajas, Pasa-altas y Pasa-bandas**) utilizando tecnologías **FIR** e **IIR**. El objetivo es analizar cómo se comportan estos filtros al aplicarse sobre señales compuestas contaminadas con ruido blanco gaussiano.

## Características del Proyecto

* **Generación de Señales:** Creación de una señal sintética multifrecuencial (5 Hz, 50 Hz y 250 Hz) con adición de ruido artificial.
* **Filtros IIR:** Implementación de filtros tipo **Butterworth** (Pasa-bajas y Pasa-altas) mediante ecuaciones de coeficientes dinámicos.
* **Filtros FIR:** Implementación de un filtro Pasa-bandas utilizando el método de **Ventana de Hamming**.
* **Fase Cero:** Uso de filtrado bidireccional (`filtfilt`) para evitar el desfase temporal en las señales de salida.
* **Visualización:** Gráficas comparativas automáticas del "Antes" y "Después" de cada proceso de filtrado.

## Estructura del Código

El script principal sigue una arquitectura limpia y académica dividida en cuatro bloques:
1. **Definición de la señal de entrada:** Configuración de frecuencias y adición de ruido.
2. **Diseño del filtro:** Cálculo de los coeficientes analíticos ($a$ y $b$).
3. **Aplicación del filtro a la señal:** Procesamiento digital de los datos vectoriales.
4. **Visualización de los resultados:** Renderizado de gráficas con `matplotlib`.

## Requisitos e Instalación

Para ejecutar este proyecto necesitas tener instalado **Python 3.x** y las siguientes librerías científicas:

```bash
pip install numpy scipy matplotlib
```
## Resultados Esperados

Al ejecutar el código, se desplegarán 4 ventanas de gráficos interactivos:
* **Gráfica 1:** Muestra la señal pura ideal oculta bajo el ruido blanco.
* **Gráfica 2 (Pasa-bajas IIR):** Aísla la componente de **5 Hz**, suavizando por completo las oscilaciones rápidas.
* **Gráfica 3 (Pasa-altas IIR):** Filtra las tendencias lentas y se enfoca en la frecuencia de **250 Hz**.
* **Gráfica 4 (Pasa-bandas FIR):** Recupera con éxito únicamente la frecuencia intermedia de **50 Hz** usando una ventana de Hamming de 101 coeficientes.

## Autor

* **Isis Cassandra Melissa Mellado Morales**
