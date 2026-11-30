# Guía de sustentación: parqueadero Supercentro

**Estudiante:** José del Carmen Pineda Alarcón  
**Actividad:** Actividad didáctica 2-M4 — Solución de un problema de parqueaderos  
**Duración objetivo:** 4 minutos y 30 segundos. Los tiempos son aproximados.

## Antes de grabar

1. Abre el [notebook ejecutado](notebooks/Problema_Parqueadero_Supercentro.ipynb).
2. Comprueba que se vean las tablas y las gráficas. No necesitas volver a ejecutar las celdas si las salidas ya están visibles.
3. Ajusta el tamaño de letra y oculta los paneles que no necesites para que los resultados se lean en pantalla.
4. Graba mostrando el notebook y desplázate lentamente siguiendo la secuencia de esta guía. Usa el cursor para señalar los valores mientras los explicas.

---

## 0:00–0:25 | 1. Presentación e introducción

**Mostrar en el notebook:** el título **«Simulación de colas: parqueadero Supercentro»** y la sección **1. Introducción**.

**Decir:**

> Buenas tardes. Soy José del Carmen Pineda Alarcón. Estudié una salida del parqueadero de Supercentro con tres cajeros automáticos y filas independientes, para conocer los tiempos de atención, las esperas y los usuarios atendidos.

---

## 0:25–0:55 | 2. Tipos de usuario y parámetros

**Mostrar en el notebook:** en **2. Metodología**, desplázate hasta la primera tabla de parámetros. Señala las filas de los cuatro tipos de usuario.

**Decir:**

> Hay usuarios rápidos, normales, lentos y muy lentos, con tiempos medios de servicio de uno, tres, cuatro y seis minutos. Sus proporciones son 25 %, 20 %, 27,5 % y 27,5 %. Dividir en partes iguales el 55 % restante es un supuesto.

---

## 0:55–1:25 | 3. Modelo y utilización

**Mostrar en el notebook:** el texto de **Supuestos e interpretación** y, debajo, la tabla que compara **3, 4 y 5 cajeros**. Señala la columna `ρ` y la fila de 3 cajeros.

**Decir:**

> La tasa total supuesta es de 0,244 llegadas por minuto, calculada mediante tasas ponderadas. Cada usuario elige un cajero con igual probabilidad. Con tres cajeros, la utilización teórica es de 29,3 % por cajero.
>
> El enunciado plantea M/M/1, pero la mezcla de tiempos de servicio no es exponencial. Por eso el modelo fiel es M/G/1 por cajero; M/M/1 es una aproximación.

---

## 1:25–1:50 | 4. Simulación, réplicas y calentamiento

**Mostrar en el notebook:** la sección **«Estimación del calentamiento y número de réplicas»** y sus dos gráficas: **«Diagnóstico temporal del período transitorio»** y **«Estabilidad de la media acumulada entre réplicas»**. Señala la línea de corte en 500 minutos.

**Decir:**

> La simulación usa SimPy, filas FIFO y semillas reproducibles. Con 30 réplicas piloto se seleccionó un calentamiento de 500 minutos; otras 40 se usaron para estimar resultados. La media acumulada ayuda a evaluar precisión, pero no prueba por sí sola el estado estable.

---

## 1:50–2:15 | 5. Punto 1: tiempos por cajero

**Mostrar en el notebook:** **Punto 1. Estadísticas descriptivas por cajero**. Señala primero la tabla completa y después la tabla pequeña **«Menor / Mayor»**.

**Decir:**

> El cajero 2 tiene el menor tiempo promedio de atención, con 3,595 minutos, y el cajero 1 el mayor, con 3,604 minutos. Los cajeros son idénticos en el modelo, por lo que estas pequeñas diferencias pueden deberse al azar.

---

## 2:15–2:40 | 6. Punto 2: usuarios por tipo

**Mostrar en el notebook:** **Punto 2. Usuarios por tipo y cajero**. Señala las filas de los tres cajeros, la fila **«Total 3 cajeros»** y la gráfica de barras.

**Decir:**

> Esta tabla muestra el promedio de cada tipo por cajero y para el sistema. Por ejemplo, hay aproximadamente 697 usuarios rápidos y 775,87 lentos en total. Son promedios por réplica en la ventana posterior al calentamiento, no usuarios por día.

---

## 2:40–3:10 | 7. Punto 3: estrategia de mejora

**Mostrar en el notebook:** el texto de **Punto 3. Suficiencia y estrategia de mejora**, la tabla de 3 y 4 cajeros y la gráfica **«Impacto de añadir un cuarto cajero»**.

**Decir:**

> La meta ilustrativa es una utilización inferior al 85 % y una espera de hasta cinco minutos. Con tres cajeros la espera estimada es 1,845 minutos y se cumplen esas metas. Con cuatro baja a 1,264 minutos: una reducción pareada de 0,582 minutos.
>
> No recomendamos ampliarlos sin evaluar costos y condiciones reales.

---

## 3:10–3:45 | 8. Punto 4: verificación, calibración y validación

**Mostrar en el notebook:** **Punto 4. Verificación, calibración y validación**. Señala la tabla de servicios por tipo y la gráfica de dos paneles **«Esperas simuladas y referencias»** y **«Sensibilidad teórica a la utilización»**.

**Decir:**

> Verificamos conservación de usuarios, esperas no negativas y un caso FIFO. También contrastamos las esperas simuladas con las fórmulas M/G/1 y M/M/1.
>
> El coeficiente de variación cuadrático es 1,52. El panel derecho muestra la sensibilidad teórica a la utilización. Se comprobaron las entradas generadas, pero aún no hay validación con datos reales.

---

## 3:45–4:10 | 9. Punto 5: antes y después del transitorio

**Mostrar en el notebook:** **Punto 5. Eliminación del estado transitorio**. Señala la tabla y la gráfica **«Antes y después de excluir el transitorio»**.

**Decir:**

> Excluimos las llegadas anteriores al minuto 500 y comparamos las mismas réplicas. La espera media pasa de 1,844 a 1,845 minutos: una diferencia pequeña. La gráfica también muestra el tiempo total y los intervalos de confianza.

---

## 4:10–4:30 | 10. Conclusión

**Mostrar en el notebook:** **4. Conclusiones**. Señala la recomendación sobre los tres cajeros y la necesidad de datos reales.

**Decir:**

> En conclusión, tres cajeros parecen suficientes bajo estos supuestos. Antes de decidir, se necesitan datos reales de llegadas, servicios y elección de filas, además de evaluar los costos. Muchas gracias.

---

## Comprobación antes de entregar el video

- Se escuchan la presentación, los cinco puntos y la conclusión.
- Las tablas y gráficas del notebook son legibles y se muestran mientras se explican.
- Se aclara que las metas de decisión y la interpretación de llegadas son supuestos.
- No se afirma que el modelo esté validado con datos reales.
- El video respeta la duración solicitada por el docente.
