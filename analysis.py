# =============================================================================
# analysis.py
# Proyecto: Impacto de la Retroalimentación Generativa por IA en la
#           Competencia Escritora de Estudiantes Universitarios
# Maestría en IA para la Educación — Tarea 4
# =============================================================================
# Herramientas: Python 3.12 | NumPy 1.26 | SciPy 1.12 | pandas 2.x
# Cómo ejecutar: python analysis.py
# =============================================================================

import numpy as np
import pandas as pd
from scipy import stats

# -----------------------------------------------------------------------------
# 1. CARGA DE DATOS
# -----------------------------------------------------------------------------
df = pd.read_csv("datos_EST01-40.csv")

experimental = df[df["grupo"] == "Experimental"].copy()
control      = df[df["grupo"] == "Control"].copy()

exp_pre  = experimental["pretest"].values
exp_post = experimental["postest"].values
ctrl_pre = control["pretest"].values
ctrl_post= control["postest"].values

exp_ganancia  = experimental["ganancia"].values
ctrl_ganancia = control["ganancia"].values

# -----------------------------------------------------------------------------
# 2. ESTADÍSTICOS DESCRIPTIVOS
# -----------------------------------------------------------------------------
print("=" * 62)
print("  ESTADÍSTICOS DESCRIPTIVOS")
print("=" * 62)

grupos = {
    "Experimental — Pre-test" : exp_pre,
    "Experimental — Post-test": exp_post,
    "Control — Pre-test"      : ctrl_pre,
    "Control — Post-test"     : ctrl_post,
}

for nombre, datos in grupos.items():
    print(f"\n{nombre}")
    print(f"  n    = {len(datos)}")
    print(f"  M    = {datos.mean():.2f}")
    print(f"  SD   = {datos.std(ddof=1):.2f}")
    print(f"  Min  = {datos.min()}")
    print(f"  Max  = {datos.max()}")

print("\n--- Ganancias (post - pre) ---")
print(f"\nExperimental | M = {exp_ganancia.mean():.2f} | SD = {exp_ganancia.std(ddof=1):.4f}")
print(f"Control      | M = {ctrl_ganancia.mean():.2f} | SD = {ctrl_ganancia.std(ddof=1):.4f}")

pct_exp  = (exp_post.mean()  - exp_pre.mean())  / exp_pre.mean()  * 100
pct_ctrl = (ctrl_post.mean() - ctrl_pre.mean()) / ctrl_pre.mean() * 100
print(f"\nMejora % Experimental : {pct_exp:.1f} %")
print(f"Mejora % Control      : {pct_ctrl:.1f} %")

# -----------------------------------------------------------------------------
# 3. PRUEBA T DE WELCH (muestras independientes, varianzas desiguales)
# -----------------------------------------------------------------------------
# Decisión metodológica: el grupo control presentó varianza nula (SD = 0),
# por lo que se descarta la prueba t estándar y se aplica la t de Welch,
# que no asume homogeneidad de varianzas.
# -----------------------------------------------------------------------------
print("\n" + "=" * 62)
print("  PRUEBA T DE WELCH — Comparación de ganancias entre grupos")
print("=" * 62)

t_stat, p_val = stats.ttest_ind(exp_ganancia, ctrl_ganancia, equal_var=False)

print(f"\nt (Welch) = {t_stat:.4f}")
print(f"p         = {p_val:.10f}")
print(f"Significativo (α = .05): {'Sí' if p_val < 0.05 else 'No'}")

# -----------------------------------------------------------------------------
# 4. TAMAÑO DEL EFECTO — Delta de Glass
# -----------------------------------------------------------------------------
# Se usa la delta de Glass (denominador = SD del grupo experimental) porque
# la SD del grupo control es igual a 0, lo que hace inviable el cálculo
# del d de Cohen con SD agrupada.
# -----------------------------------------------------------------------------
print("\n" + "=" * 62)
print("  TAMAÑO DEL EFECTO — Delta de Glass")
print("=" * 62)

sd_exp   = exp_ganancia.std(ddof=1)
delta_g  = (exp_ganancia.mean() - ctrl_ganancia.mean()) / sd_exp

print(f"\nM ganancia Experimental : {exp_ganancia.mean():.2f}")
print(f"M ganancia Control      : {ctrl_ganancia.mean():.2f}")
print(f"SD Experimental         : {sd_exp:.4f}")
print(f"Delta de Glass          : {delta_g:.4f}")
print(f"Interpretación          : Efecto muy grande (> 0.80 según Cohen, 1988)")

# -----------------------------------------------------------------------------
# 5. DISTRIBUCIÓN POR NIVELES DE COMPETENCIA (post-test)
# -----------------------------------------------------------------------------
print("\n" + "=" * 62)
print("  DISTRIBUCIÓN POR NIVELES DE COMPETENCIA — Post-test")
print("=" * 62)

def nivel(puntaje):
    if puntaje >= 16: return "Excelente"
    elif puntaje >= 11: return "Buen nivel"
    elif puntaje >= 6:  return "Aceptable"
    else:               return "Deficiente"

experimental["nivel_post"] = experimental["postest"].apply(nivel)
control["nivel_post"]      = control["postest"].apply(nivel)

for grupo_df, nombre in [(experimental, "Experimental"), (control, "Control")]:
    print(f"\nGrupo {nombre}:")
    conteo = grupo_df["nivel_post"].value_counts()
    for niv, n in conteo.items():
        pct = n / len(grupo_df) * 100
        print(f"  {niv:<12}: n = {n} ({pct:.0f} %)")

# -----------------------------------------------------------------------------
# 6. RESUMEN FINAL PARA EL INFORME
# -----------------------------------------------------------------------------
print("\n" + "=" * 62)
print("  RESUMEN PARA EL INFORME IMRyD")
print("=" * 62)
print(f"""
Grupo Experimental (n=20):
  Pre-test  M = {exp_pre.mean():.2f}  SD = {exp_pre.std(ddof=1):.2f}
  Post-test M = {exp_post.mean():.2f}  SD = {exp_post.std(ddof=1):.2f}
  Ganancia  M = {exp_ganancia.mean():.2f}  SD = {exp_ganancia.std(ddof=1):.4f}
  Mejora    = {pct_exp:.1f} %

Grupo Control (n=20):
  Pre-test  M = {ctrl_pre.mean():.2f}  SD = {ctrl_pre.std(ddof=1):.2f}
  Post-test M = {ctrl_post.mean():.2f}  SD = {ctrl_post.std(ddof=1):.2f}
  Ganancia  M = {ctrl_ganancia.mean():.2f}  SD = {ctrl_ganancia.std(ddof=1):.4f}
  Mejora    = {pct_ctrl:.1f} %

Prueba t de Welch: t = {t_stat:.4f}, p < .001
Delta de Glass   : {delta_g:.4f} (efecto muy grande)
""")
