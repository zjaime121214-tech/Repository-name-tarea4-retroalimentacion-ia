# Bitácora de Prompts — Tarea 4
**Proyecto:** Impacto de la Retroalimentación Generativa por IA en la Competencia Escritora de Estudiantes Universitarios  
**Maestría en IA para la Educación | Investigación e Innovación**  
**Herramienta utilizada:** Claude Sonnet (Anthropic)  
**Período de uso:** Mayo–Junio 2026

---

> Esta bitácora registra todos los prompts utilizados con herramientas de IA durante la elaboración del informe final, junto con la sección a la que corresponden y la revisión humana aplicada. Su propósito es garantizar la transparencia, trazabilidad y reproducibilidad del proceso investigativo.

---

## SECCIÓN: Análisis de Datos (§3.4)

### Prompt 1 — Justificación estadística
**Herramienta:** Claude Sonnet  
**Prompt enviado:**
```
Tengo dos grupos (experimental n=20 y control n=20). Las ganancias del grupo 
control tienen desviación estándar = 0 (todos obtuvieron exactamente +2 puntos). 
¿Qué prueba estadística es más adecuada para comparar las ganancias entre grupos 
y qué tamaño del efecto debo reportar?
```
**Respuesta utilizada:** Claude recomendó la prueba t de Welch (no asume homogeneidad de varianzas) y la delta de Glass como tamaño del efecto, dado que la SD del grupo control es cero.  
**Revisión humana:** Los investigadores verificaron la recomendación contrastándola con literatura de metodología estadística (Field, 2018). Se adoptó la sugerencia tras confirmar su pertinencia.

---

### Prompt 2 — Interpretación del tamaño del efecto
**Herramienta:** Claude Sonnet  
**Prompt enviado:**
```
La delta de Glass obtenida es 9.21. ¿Cómo interpreto este valor? ¿Qué 
significa en términos prácticos para un estudio educativo?
```
**Respuesta utilizada:** Claude explicó que valores superiores a 0.80 se consideran "grandes" según Cohen (1988), y que 9.21 indica una diferencia prácticamente completa entre grupos.  
**Revisión humana:** Los investigadores cotejaron la interpretación con los criterios de Cohen (1988) y la incorporaron al informe con lenguaje propio.

---

## SECCIÓN: Resultados (§4)

### Prompt 3 — Redacción de la sección de Resultados
**Herramienta:** Claude Sonnet  
**Prompt enviado:**
```
Redacta la sección de Resultados de un informe IMRyD en español académico. 
Los datos son:
- Grupo experimental (n=20): pre-test M=10.60 SD=1.27, post-test M=18.50 SD=1.05, 
  ganancia M=7.90 SD=0.64, mejora 74.5%
- Grupo control (n=20): pre-test M=10.60 SD=1.10, post-test M=12.60 SD=1.10, 
  ganancia M=2.00 SD=0.00, mejora 18.9%
- Prueba t de Welch: t(19)=41.18, p<.001
- Delta de Glass: 9.21
Incluye tres tablas: (1) descriptivos, (2) inferencial, (3) distribución por niveles.
No interpretes los resultados, solo preséntelos.
```
**Respuesta utilizada:** Se usó la estructura propuesta y parte de la redacción descriptiva.  
**Revisión humana:** Ambos integrantes revisaron cada párrafo, ajustaron el lenguaje, verificaron que los números coincidieran exactamente con los calculados en analysis.py y eliminaron cualquier interpretación prematura.

---

## SECCIÓN: Discusión (§5)

### Prompt 4 — Estructura de la Discusión
**Herramienta:** Claude Sonnet  
**Prompt enviado:**
```
¿Cuál es la estructura recomendada para una sección de Discusión en formato 
IMRyD para un estudio cuasi-experimental en educación? El estudio analiza el 
impacto de retroalimentación por IA en escritura académica universitaria.
```
**Respuesta utilizada:** Claude sugirió el esquema: (1) interpretación vinculada al objetivo, (2) contraste de hipótesis, (3) diálogo con literatura, (4) hallazgos inesperados, (5) limitaciones.  
**Revisión humana:** Se adoptó la estructura sugerida, que coincide con los requisitos de la rúbrica.

### Prompt 5 — Redacción de la interpretación principal
**Herramienta:** Claude Sonnet  
**Prompt enviado:**
```
Redacta el párrafo de interpretación del hallazgo principal de la Discusión. 
La hipótesis era: "la retroalimentación generativa por IA mejora significativamente 
la competencia escritora". Los resultados la confirman: t(19)=41.18 p<.001, 
delta de Glass=9.21. Conecta el hallazgo con el objetivo general del estudio. 
Extensión: 150-200 palabras. Tono académico en español.
```
**Respuesta utilizada:** Se tomó la base del párrafo y se reescribió con vocabulario propio.  
**Revisión humana:** Reescritura completa por ambos integrantes para asegurar voz académica propia y precisión conceptual.

### Prompt 6 — Contraste con literatura (3 artículos)
**Herramienta:** Claude Sonnet  
**Prompt enviado:**
```
Redacta los párrafos de contraste con la literatura para la Discusión. 
Usa estos tres artículos:
1. Escalante et al. (2023) — GPT-4 y escritura en L2
2. Zhang et al. (2025) — retroalimentación híbrida IA + docente
3. Mekheimer (2025) — frecuencia de revisión con IA y calidad de escritura
Indica convergencias y divergencias con nuestros resultados. 
No uses citas textuales, solo paráfrasis.
```
**Respuesta utilizada:** Estructura general de los párrafos de contraste.  
**Revisión humana:** Ambos integrantes verificaron que cada artículo fuera correctamente representado, que los DOIs estuvieran activos y que no hubiera atribuciones incorrectas.

### Prompt 7 — Hallazgo inesperado
**Herramienta:** Claude Sonnet  
**Prompt enviado:**
```
En nuestro estudio, el grupo control tuvo varianza cero en las ganancias 
(todos los 20 estudiantes mejoraron exactamente 2 puntos). ¿Qué hipótesis 
explicativas podría tener este resultado inesperado en un estudio educativo?
```
**Respuesta utilizada:** Dos hipótesis explicativas (estandarización docente / efecto techo del instrumento).  
**Revisión humana:** Los investigadores evaluaron la plausibilidad de cada hipótesis a la luz del contexto de la intervención y seleccionaron las más relevantes.

### Prompt 8 — Limitaciones del estudio
**Herramienta:** Claude Sonnet  
**Prompt enviado:**
```
Lista las limitaciones más relevantes de un estudio cuasi-experimental con 
n=40, duración de 6 semanas, muestreo por conveniencia, sin aleatorización, 
que analiza solo puntuación total de una rúbrica (sin subescalas) y no mide 
actitudes. Redáctalas en tono académico para la sección de Discusión.
```
**Respuesta utilizada:** Lista base de limitaciones.  
**Revisión humana:** Se seleccionaron las 5 más pertinentes para este estudio específico, se reescribieron con lenguaje propio y se añadieron detalles contextuales propios de la investigación.

---

## SECCIÓN: Revisión de coherencia IMRyD

### Prompt 9 — Revisión de coherencia general
**Herramienta:** Claude Sonnet  
**Prompt enviado:**
```
Revisa si las siguientes secciones de un informe IMRyD son coherentes entre sí: 
¿Los objetivos de la Introducción se responden en la Discusión? 
¿Los métodos descritos en Metodología se corresponden con el análisis reportado 
en Resultados? Señala cualquier inconsistencia.
[Se adjuntó el borrador completo del informe]
```
**Respuesta utilizada:** Claude identificó que la sección §5.1 debía vincular explícitamente el hallazgo al objetivo general, y que la §5.4 estaba incompleta (párrafo cortado).  
**Revisión humana:** Los investigadores corrigieron ambos puntos señalados y verificaron la coherencia final del documento completo.

---

## Registro de revisión humana global

| Integrante | Secciones revisadas | Tipo de revisión |
|---|---|---|
| Estudiante 1 | Introducción, Marco Teórico, Metodología, Referencias | Verificación de fuentes, DOIs activos, estilo APA 7.ª |
| Estudiante 2 | Análisis de Datos, Resultados, Discusión, Declaración IA | Verificación estadística, coherencia argumentativa, completitud de limitaciones |
| Ambos | Informe completo | Revisión final de coherencia IMRyD, formato y entrega |

---

*Bitácora elaborada en cumplimiento de los requisitos de transparencia del uso de IA establecidos en la Tarea 4 — Maestría en IA para la Educación, 2026.*
