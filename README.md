# Simulación de colas: parqueadero Supercentro

Estudio de una salida con tres cajeros automáticos, filas FIFO independientes y cuatro perfiles de usuario. Se comparan la configuración actual y una alternativa de cuatro cajeros mediante eventos discretos, con 30 réplicas piloto y 40 réplicas principales reproducibles.

## Modelo y supuestos

Los perfiles tienen tiempos de servicio exponenciales condicionales con medias de 1, 3, 4 y 6 minutos. Sus proporciones respectivas son 25 %, 20 %, 27,5 % y 27,5 %. El reparto del 55 % restante es un supuesto ajustable. Para resolver la ambigüedad de las llegadas se adopta la tasa total **λ = Σ(pᵢ / aᵢ) = 0,244286 usuarios/min**, donde `aᵢ` es la media de llegada proporcionada. Después se asigna un tipo con probabilidad `pᵢ`: por tanto, la tasa efectiva del tipo es `λpᵢ` y sus tiempos medios entre llegadas efectivos no son necesariamente `aᵢ`.

Cada llegada elige un cajero con probabilidad `1/c`; no hay cambio de fila ni abandono. La carga de cada cajero es `ρ = (λ/c)E[S]`, con `E[S] = 3,6 min`. Si el servicio global fuera una única exponencial, sería un **M/M/1** con `μ = 1/E[S]` y `Wq = (λ/c)E[S]²/(1−ρ)`. Sin embargo, la mezcla real de exponentiales de medias distintas **no es exponencial**. Por ello, el modelo fiel es **M/G/1** y su espera teórica se compara con la simulación mediante `Wq = (λ/c)E[S²]/(2(1−ρ))`. La fórmula M/M/1 se muestra solo como aproximación.

La mezcla tiene `Var(S) = 19,74 min²` y coeficiente de variación cuadrático `Cs² = 1,5231`. El [contraste de dos paneles](resultados/05_verificacion_teorica.png) compara las esperas simuladas por cajero con ambas referencias y muestra una curva de sensibilidad teórica a la utilización. No se modifican las tasas de llegada ni se considera esa gráfica una validación con datos reales.

El calentamiento se selecciona con una heurística explícita basada en 30 réplicas piloto independientes; las estimaciones usan 40 réplicas nuevas. El horizonte es de 12 000 minutos por réplica y los conteos posteriores al corte incluyen las llegadas que finalizan después del horizonte. Los intervalos t del 95 % se calculan sobre promedios de réplicas. Las metas `ρ < 0,85` y `Wq ≤ 5 min` son ilustrativas, no datos reales ni garantía de servicio. No se cuenta con datos empíricos para validar el modelo externamente.

## Estructura

```text
EA_04_SIMULACIÓN/
├── README.md
├── requirements.txt
├── GUION_VIDEO_SUSTENTACION.md
├── generar_documento.py
├── Pineda_Jose_problemaParqueadero.docx
├── Pineda_Jose_problemaParqueadero.html
├── notebooks/
│   └── Problema_Parqueadero_Supercentro.ipynb
└── resultados/
    ├── 01_calentamiento.png
    ├── 02_media_acumulada.png
    ├── 03_usuarios_por_tipo.png
    ├── 04_mejora_tres_cuatro.png
    ├── 05_verificacion_teorica.png
    ├── 06_antes_despues.png
    └── Resumen_Simulacion_Parqueadero.xlsx
```

## Instalación y ejecución en Windows

Desde PowerShell, ubícate en esta carpeta. Se probó con Python 3.14; las versiones están fijadas en `requirements.txt`.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyter notebook
```

Abre el notebook y ejecuta todas las celdas en orden. También puedes ejecutarlo sin interfaz y regenerar el informe Word:

```powershell
.\.venv\Scripts\python.exe -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=600 notebooks\Problema_Parqueadero_Supercentro.ipynb
.\.venv\Scripts\python.exe generar_documento.py
```

Ejecuta desde la carpeta del proyecto o desde `notebooks/`: el notebook escribe las seis gráficas a 300 DPI y el Excel en `resultados/`, sobrescribiendo esas salidas generadas. `generar_documento.py` utiliza el notebook ya ejecutado; actualiza el Word después de cada ejecución. Si los parámetros cambian, revisa y actualiza también el guion.

## Evidencias de la actividad

| Criterio | Evidencia |
|---|---|
| 1. Menor y mayor tiempo de atención | Tabla de extremos y hoja `Punto1_Atencion` del [resumen Excel](resultados/Resumen_Simulacion_Parqueadero.xlsx). |
| 2. Promedios por tipo y cajero | Hoja `Punto2_Usuarios` y [gráfica de usuarios](resultados/03_usuarios_por_tipo.png). |
| 3. Criterio y simulación mejorada | Hoja `Punto3_Mejora` y [comparación de tres y cuatro cajeros](resultados/04_mejora_tres_cuatro.png). |
| 4. Verificación, calibración y validación | Hoja `Punto4_Validacion` y [contraste teórico](resultados/05_verificacion_teorica.png). La validación empírica está pendiente. |
| 5. Calentamiento y contraste | Hoja `Punto5_Transitorio`, [diagnóstico temporal](resultados/01_calentamiento.png) y [antes/después](resultados/06_antes_despues.png). |
| Réplicas | [Media acumulada](resultados/02_media_acumulada.png). |
| Documento y sustentación | [Informe Word](Pineda_Jose_problemaParqueadero.docx), [informe HTML](Pineda_Jose_problemaParqueadero.html) y [guion de video](GUION_VIDEO_SUSTENTACION.md). |
