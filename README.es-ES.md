# 🈯 Mandarin Tone Trainer (Prosody-AI)

Un motor de **Evaluación de Pronunciación (PPA)** de alto rendimiento diseñado para proporcionar retroalimentación a nivel de sílaba para estudiantes de chino mandarín. Este proyecto analiza el **ADN Acústico** de los tonos mediante la extracción de la Frecuencia Fundamental ($F_0$) y el Dynamic Time Warping.

---

## 🚀 Características Principales

* **Segmentación Adaptativa de Sílabas:** Utiliza el análisis de la envolvente de energía con detección adaptativa del piso de ruido para dividir el audio en unidades fonológicas distintas.
* **Motor de Calificación Multiplicativo:** Implementa matemáticas de calificación estrictas que combinan la distancia Euclidiana normalizada por Z-score con la Correlación de Pearson ($r^2$) para penalizar las formas tonales incorrectas.
* **Alineación Elástica en el Tiempo:** Aprovecha el **Dynamic Time Warping (DTW)** para comparar equitativamente el intento de un estudiante frente a un profesor nativo, independientemente de la velocidad del habla.
* **Retroalimentación Diagnóstica:** Proporciona un "Boletín de Calificaciones" detallado que desglosa la precisión de cada sílaba individual en una oración.
* **Suite de Pruebas para Desarrolladores:** Incluye un módulo de "Estudiante Ficticio" para simular mandarín con acento inglés para la verificación algorítmica.

---

## 🛠️ Arquitectura Técnica

El sistema está construido como un pipeline modular para garantizar una **Microlatencia** y facilitar el futuro **Despliegue en el Edge**.


### Pipeline de Datos:
1.  **Extracción:** Seguimiento de tono mediante Autocorrelación y extracción de energía RMS.
2.  **Transformación:** Los valores de tono se convierten a semitonos relativos (Z-scores) para asegurar la invariancia del hablante (calificando el tono, no la profundidad de la voz).
3.  **Alineación:** Búsqueda de ruta DTW $O(N \cdot M)$ para sincronizar series temporales no lineales.
4.  **Análisis:** Se utiliza la correlación estadística como un multiplicador de confianza para la calificación final.

---

## 📂 Estructura del Proyecto

```text
.
├── core/
│   ├── generator.py     # Síntesis de audio del profesor (gTTS/Pypinyin)
│   ├── recorder.py      # Captura de audio local
│   ├── visualizer.py    # Trazado de tono y segmentos basado en Matplotlib
│   └── fake_student.py  # Modo de Prueba ACC/CI para acentos ingleses
├── dsp/
│   ├── features.py      # Extracción de Tono ($F_0$) y Energía (RMS)
│   ├── segmentation.py  # División de sílabas por envolvente de energía adaptativa
│   └── scoring.py       # Lógica de DTW y Correlación de Pearson
└── main.py              # Capa de orquestación y CLI de lecciones
