# 📌 COMIENZA AQUÍ - GUÍA RÁPIDA (5 MINUTOS)

## ¿Qué es esto?

Un **sistema completo de análisis de datos** basado en 4 pipelines automáticos.

```
4 CSVs → Pipeline 1 → Pipeline 2 → Pipeline 3 → Pipeline 4 → Dataset listo
 (Raw)   (Ingestion) (Cleaning)  (Transform)  (Validation)   (Análisis)
```

---

## 🚀 EJECUTAR AHORA (3 pasos)

### Paso 1: Abre PowerShell
```
Presiona: Win + X
Selecciona: Windows PowerShell
```

### Paso 2: Ejecuta estos comandos
```powershell
cd C:\Users\W608-PCXX\Desktop\Evaluacion_1
.\.venv\Scripts\Activate.ps1
python run_all_pipelines.py
```

### Paso 3: Espera (2-5 minutos)
```
Verás mucho texto con ✓, ⚠️, 📊, etc.
Cuando termine, verás: "¡Proyecto completado! 🎉"
```

---

## 📊 ¿Qué va a pasar?

### Pipeline 1: Carga CSVs
```
evaluaciones.csv ──┐
empleados.csv    ─ ├─→ ANALIZA → diagnostico_inicial.json
capacitaciones.csv ┤
ausencias.csv ────┘
```

### Pipeline 2: Limpia datos
```
Datos raw → Elimina nulos → Elimina duplicados → datos_validados
```

### Pipeline 3: Integra y crea features
```
4 datasets limpios → 1 dataset integrado → Agregar features → dataset_codificado.csv
```

### Pipeline 4: Valida y reporta
```
Dataset final → Validaciones → Score de calidad → resumen_ejecutivo.json
```

---

## ✅ ¿Cómo sé que funcionó?

Después de ejecutar, verás en `data/08_reporting/`:

```
✓ diagnostico_inicial.json
✓ estadisticas_limpieza.json
✓ resumen_transformacion.json
✓ resumen_ejecutivo.json
```

---

## 📁 ¿Dónde están los resultados?

```
data/08_reporting/
├─ diagnostico_inicial.json         ← Ver esto primero
├─ problemas_calidad_detectados.json
├─ estadisticas_limpieza.json
├─ resumen_transformacion.json
├─ validacion_final.json
├─ metricas_comparativas.json
├─ reporte_calidad.json
└─ resumen_ejecutivo.json           ← Ver esto al final

data/03_primary/
├─ dataset_integrado.csv
├─ dataset_con_features.csv
├─ dataset_codificado.csv           ← El más importante
└─ mapeo_codificacion.json
```

---

## 📖 Leer resultados (IMPORTANTE)

### Ver archivo JSON en VS Code:
```
1. Click derecho en archivo .json
2. Selecciona "Open Preview" (o Ctrl+Shift+V)
3. Se abre con formato legible
```

### Ver en Python:
```python
import json
with open('data/08_reporting/resumen_ejecutivo.json') as f:
    datos = json.load(f)
    print(datos)
```

---

## 🎯 ¿Qué sigue?

### Opción 1: Ver gráficos (Recomendado para principiantes)
```bash
jupyter lab notebooks/01_pipeline_1_analisis.ipynb
# Se abre en el navegador
# Tienes gráficos, tablas, análisis
```

### Opción 2: Cargar datos en Python
```python
import pandas as pd
df = pd.read_csv('data/03_primary/dataset_codificado.csv')
print(df.info())
print(df.head())
```

### Opción 3: Crear tus propios análisis
```python
# Ya tienes el dataset limpios
# Puedes hacer cualquier análisis que quieras
```

---

## 📚 Documentación Completa

| Archivo | Cuándo leerlo | Duración |
|---------|---------------|----------|
| **INICIO_AQUI.md** | Primero (AHORA) | 5 min |
| **GUIA_COMPLETA_PIPELINES.md** | Si necesitas detalles | 20 min |
| **PROYECTO_COMPLETADO.md** | Para entender todo | 15 min |
| **PIPELINE_1_VISUAL.md** | Si prefieres diagramas | 10 min |

---

## 🐛 Si algo falla

### Error: "No module named 'kedro'"
```bash
pip install -r requirements.txt
```

### Error: "CSV not found"
```
Verifica que existen:
C:\Users\W608-PCXX\Desktop\Evaluacion_1\data\01_raw\
├─ evaluaciones.csv
├─ empleados.csv
├─ capacitaciones.csv
└─ ausencias.csv
```

### Error: "Pipeline not found"
```bash
# Borra cache
rm -Recurse src/evaluacion_1/__pycache__

# Reintenta
python run_all_pipelines.py
```

---

## 💡 Conceptos clave

| Término | Significado |
|---------|------------|
| **Pipeline** | Secuencia automática de tareas |
| **Node** | Una tarea dentro del pipeline |
| **Nulos** | Valores faltantes (NaN) |
| **Duplicados** | Filas repetidas |
| **Features** | Nuevas variables creadas |
| **Codificación** | Convertir texto a números |
| **CSV** | Archivo de datos separado por comas |
| **JSON** | Archivo con datos en formato estructurado |

---

## ✨ Características especiales

✅ **Automático** - Sin intervención manual
✅ **Completo** - Carga, limpia, transforma, valida
✅ **Profesional** - Usa estándares de la industria
✅ **Documentado** - Todo está explicado
✅ **Escalable** - Fácil agregar más pipelines

---

## 🎓 Nivel de Dificultad

```
Para ejecutar:        ⭐ (muy fácil)
Para entender:        ⭐⭐⭐ (moderado)
Para modificar:       ⭐⭐⭐⭐ (avanzado)
```

---

## ⏱️ Tiempo estimado

| Tarea | Tiempo |
|-------|--------|
| Ejecutar pipelines | 2-5 min |
| Ver resultados | 5 min |
| Explorar con Jupyter | 15-30 min |
| Entender todo | 1-2 horas |

---

## 🎯 MI RECOMENDACIÓN

### Para HACKER (quiere todo ya):
```bash
python run_all_pipelines.py
```

### Para CURIOSO (quiere entender):
```
1. Lee GUIA_COMPLETA_PIPELINES.md
2. Ejecuta python run_all_pipelines.py
3. Abre jupyter lab notebooks/01_pipeline_1_analisis.ipynb
4. Explora datos
```

### Para DEVELOPER (quiere modificar):
```
1. Lee PROYECTO_COMPLETADO.md
2. Explora src/evaluacion_1/pipelines/
3. Lee nodes.py en cada pipeline
4. Modifica según necesites
5. Ejecuta con: kedro run --pipeline=pipeline_X
```

---

## 🚀 ¡COMIENZA AHORA!

```
1. Abre PowerShell
2. Ejecuta:
   cd C:\Users\W608-PCXX\Desktop\Evaluacion_1
   .\.venv\Scripts\Activate.ps1
   python run_all_pipelines.py
3. Espera a que termine
4. Abre data/08_reporting/resumen_ejecutivo.json
5. ¡Disfruta de tus datos limpios! 🎉
```

---

## 📞 Preguntas Frecuentes

**P: ¿Cuánto tarda?**
R: 2-5 minutos por primera vez

**P: ¿Puedo ver el progreso?**
R: Sí, verás logs en tiempo real

**P: ¿Qué pasa con mis datos originales?**
R: Se mantienen intactos en data/01_raw/

**P: ¿Puedo ejecutar solo un pipeline?**
R: Sí, ve a GUIA_COMPLETA_PIPELINES.md

**P: ¿Puedo modificar el código?**
R: Sí, está en src/evaluacion_1/pipelines/

---

## 🎊 ¡YA ESTÁS LISTO!

Tu sistema de análisis está completo y funcionando.

**Próximo paso: Ejecuta `python run_all_pipelines.py` 🚀**

---

*Si necesitas más información, ve a GUIA_COMPLETA_PIPELINES.md*
