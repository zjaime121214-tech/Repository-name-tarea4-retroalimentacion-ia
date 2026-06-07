# Tarea 4 — Impacto de la Retroalimentación Generativa por IA en la Competencia Escritora

**Maestría en Inteligencia Artificial para la Educación**  
**Curso:** Investigación e Innovación para la Educación  
**Docente:** Lic. Víctor Alejandro Bosquez Barcenes, PhD.  
**Fecha de entrega:** 7 de junio de 2026

---

## Descripción del proyecto

Este repositorio contiene los materiales del proyecto de investigación aplicada que analiza el impacto de la retroalimentación generativa por inteligencia artificial en el desarrollo de la competencia escritora de estudiantes universitarios.

**Pregunta de investigación:** ¿Cómo influye la retroalimentación generativa por inteligencia artificial en el desarrollo de la competencia escritora de estudiantes universitarios?

**Diseño:** Cuasi-experimental, cuantitativo, n = 40 (20 Experimental / 20 Control)

---

## Archivos del repositorio

| Archivo | Descripción |
|---|---|
| `datos_EST01-40.csv` | Datos anonimizados de pre-test y post-test (n=40) |
| `analysis.py` | Script Python con todo el análisis estadístico |
| `bitacora_prompts.md` | Bitácora completa de prompts usados con IA |
| `README.md` | Este archivo |

---

## Cómo ejecutar el análisis

### Requisitos
```
Python 3.12+
numpy >= 1.26
scipy >= 1.12
pandas >= 2.0
```

### Instalación de dependencias
```bash
pip install numpy scipy pandas
```

### Ejecución
```bash
python analysis.py
```

El script cargará automáticamente `datos_EST01-40.csv` y mostrará en consola:
- Estadísticos descriptivos por grupo (pre-test y post-test)
- Resultados de la prueba t de Welch
- Delta de Glass (tamaño del efecto)
- Distribución de estudiantes por nivel de competencia en el post-test
- Resumen final para el informe IMRyD

---

## Resultados principales

| Métrica | Valor |
|---|---|
| Ganancia media Grupo Experimental | 7.90 pts. |
| Ganancia media Grupo Control | 2.00 pts. |
| Prueba t de Welch | t(19) = 41.18, p < .001 |
| Delta de Glass | 9.21 (efecto muy grande) |
| % Experimental en nivel Excelente (post-test) | 100 % |
| % Control en nivel Excelente (post-test) | 0 % |

---

## Herramientas de IA utilizadas

- **ChatGPT-4 (OpenAI):** Retroalimentación de textos del grupo experimental durante la intervención
- **Grammarly (Grammarly Inc.):** Corrección ortográfica y de puntuación en el grupo experimental
- **Claude Sonnet (Anthropic):** Apoyo en análisis estadístico, redacción de Resultados y Discusión
- **Python 3.12 + NumPy 1.26 + SciPy 1.12:** Cómputo estadístico (ver `analysis.py`)

Todas las salidas de IA fueron revisadas críticamente por los investigadores. Ver `bitacora_prompts.md` para el detalle completo.

---

## Declaración ética

Los datos de este repositorio están completamente anonimizados. Los participantes fueron identificados con códigos alfanuméricos (EST-01 a EST-40). Ningún archivo contiene nombres, correos electrónicos u otro dato que permita identificar a los participantes.
