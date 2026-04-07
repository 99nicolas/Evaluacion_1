# 📊 PIPELINE 1: DATA INGESTION - RESUMEN VISUAL

## 🎯 Objetivo

Cargar los 4 CSVs, explorar y detectar problemas de calidad para establecer la base del análisis.

---

## 📥 Entrada

```
data/01_raw/
├── evaluaciones.csv
├── empleados.csv
├── capacitaciones.csv
└── ausencias.csv
```

---

## 🔄 Flujo del Pipeline

```
┌─────────────────────┐
│  CARGAR DATOS RAW   │  ← Lee los 4 CSVs
│    (Node 1)         │     Valida carga
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  EXPLORACIÓN INICIAL│  ← Shape, dtypes, head()
│    (Node 2)         │     describe(), info()
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ DETECCIÓN PROBLEMAS │  ← Nulos, duplicados
│    (Node 3)         │     Columnas vacías
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ GENERAR REPORTE     │  ← Reporte consolidado
│    (Node 4)         │     Resumen ejecutivo
└─────────────────────┘
```

---

## 📤 Salida

```
data/04_feature/
└── datos_raw_cargados.pkl         (Los 4 DataFrames)

data/08_reporting/
├── exploracion_datos_raw.json     (Información exploratoria)
├── problemas_calidad_detectados.json  (Problemas hallados)
└── diagnostico_inicial.json       (Reporte consolidado)
```

---

## 📋 Detalles de Cada Node

### Node 1: Cargar Datos RAW
```
INPUT:  evaluaciones.csv, empleados.csv, capacitaciones.csv, ausencias.csv
OUTPUT: datos_raw_cargados (Pickle)

Acciones:
  ✓ Lee cada CSV en un DataFrame
  ✓ Valida que se cargaron correctamente
  ✓ Guarda los 4 en un diccionario
```

### Node 2: Exploración Inicial
```
INPUT:  datos_raw_cargados
OUTPUT: exploracion_datos_raw (JSON)

Información recolectada por cada dataset:
  📊 Shape:  número de filas y columnas
  📋 Dtypes: tipos de datos por columna
  👀 Head:   primeras 5 filas
  📈 Describe: estadísticas (mean, std, min, max, etc)
  🔍 Info:   información de memoria y nulos
```

### Node 3: Detección de Problemas
```
INPUT:  datos_raw_cargados, exploracion_datos_raw
OUTPUT: problemas_calidad_detectados (JSON)

Problemas detectados:
  ⚠️  Valores nulos (cantidad y %)
  ⚠️  Filas duplicadas
  ⚠️  Columnas completamente vacías
  ⚠️  Alertas especiales (strings muy largos, tipos inconsistentes)
```

### Node 4: Generar Reporte
```
INPUT:  exploracion_datos_raw, problemas_calidad_detectados
OUTPUT: reporte_diagnostico (JSON)

Contenido del reporte:
  ✓ Exploración de todos los datasets
  ✓ Todos los problemas detectados
  📊 Resumen: datasets_cargados, datasets_con_problemas, total_alertas
```

---

## 📊 Ejemplo de Salida

### Terminal Output
```
============================================================
EXPLORACION: EVALUACIONES
============================================================

📊 Dimensiones: 100 filas × 5 columnas

📋 Tipos de datos:
empleado_id      int64
puntaje_a        float64
puntaje_b        float64
comentario       object
fecha             object
dtype: object

👀 Primeras 5 filas:
  empleado_id puntaje_a puntaje_b  comentario                fecha
0          10      85.0       88.0  Buen desempeño          2024-01-15
1          11      90.0       87.0  Excelente                2024-01-15
2          12      75.0        NaN  Necesita mejorar         2024-01-15
3          13      82.0       85.0  Promedio                 2024-01-16
4          14      NaN        80.0  Ausente en evaluación    2024-01-16

📈 Estadísticas descriptivas:
       empleado_id  puntaje_a  puntaje_b
count   100.000000 95.000000  98.000000
mean    155.540000 82.105263  83.469388
std      31.844393  6.921562   5.637841
min      10.000000 70.000000  68.000000
25%     132.250000 77.000000  79.000000
50%     155.500000 82.000000  83.000000
75%     178.750000 87.000000  87.000000
max     200.000000 95.000000  95.000000

🔍 Información general:
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 100 entries, 0 to 99
Data columns (total 5 columns):
...

============================================================
DETECCION DE PROBLEMAS: EVALUACIONES
============================================================

⚠️  VALORES NULOS encontrados:
   - puntaje_a: 5 (5.00%)
   - puntaje_b: 2 (2.00%)

✓ FILAS DUPLICADAS: 0
✓ COLUMNAS VACÍAS: 0
✓ ALERTAS: 0

============================================================
📋 RESUMEN DEL REPORTE
============================================================
✓ Datasets cargados: 4
⚠️  Datasets con problemas: 2
🔔 Total de alertas: 3
```

### JSON Output Ejemplo
```json
{
  "diagnostico_inicial.json": {
    "titulo": "REPORTE DE DIAGNOSTICO INICIAL - PIPELINE 1",
    "etapa": "Data Ingestion",
    "resumen": {
      "datasets_cargados": 4,
      "datasets_con_problemas": 2,
      "total_alertas": 3
    },
    "exploracion": {
      "evaluaciones": {
        "shape": [100, 5],
        "null_percentage": {
          "empleado_id": 0.0,
          "puntaje_a": 5.0,
          "puntaje_b": 2.0,
          "comentario": 0.0,
          "fecha": 0.0
        }
      }
    }
  }
}
```

---

## 🎯 Indicadores Clave

### Qué buscar después de ejecutar

| Indicador | Sano | Alerta | Crítico |
|-----------|------|--------|---------|
| **Nulos** | 0-5% | 5-25% | >25% |
| **Duplicados** | 0 | <5% | >5% |
| **Columnas vacías** | 0 | 1+ | >1 |
| **Tipos inconsistentes** | Homogéneos | Mixtos | Mayormente incorrectos |

---

## 🚀 Cómo Ejecutar

### Opción Rápida (Terminal)
```bash
cd C:\Users\W608-PCXX\Desktop\Evaluacion_1
.\.venv\Scripts\Activate.ps1
kedro run --pipeline=pipeline_1_data_ingestion
```

### Opción Interactiva (Jupyter)
```bash
cd C:\Users\W608-PCXX\Desktop\Evaluacion_1
jupyter lab notebooks/01_pipeline_1_analisis.ipynb
```

### Opción Script
```bash
python run_pipeline_1.py
```

---

## 📚 Documentación

- **Detalles técnicos**: `src/evaluacion_1/pipelines/pipeline_1_data_ingestion/README.md`
- **Código**: `src/evaluacion_1/pipelines/pipeline_1_data_ingestion/nodes.py`
- **Notebook interactivo**: `notebooks/01_pipeline_1_analisis.ipynb`
- **Guía de ejecución**: `EJECUTAR_PIPELINE_1.md`

---

## ✅ Checklist Previo a Ejecutar

- [ ] Ambiente virtual activado (.venv)
- [ ] Dependencias instaladas (`pip install -r requirements.txt`)
- [ ] CSV de entrada en `data/01_raw/`
- [ ] Directorio `data/08_reporting/` existe
- [ ] Directorio `data/04_feature/` existe

---

## 🎓 Después de Ejecutar

1. ✅ Revisa `diagnostico_inicial.json` para un resumen rápido
2. ✅ Abre el notebook `01_pipeline_1_analisis.ipynb` para análisis visual
3. 👉 Usa los problemas detectados para crear **Pipeline 2: Data Cleaning**
4. 👉 Define estrategias de limpieza según los problemas hallados

---

**¡Listo para ejecutar! 🚀**
