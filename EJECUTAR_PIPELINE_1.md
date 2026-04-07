# 🚀 PIPELINE 1: DATA INGESTION - GUÍA DE EJECUCIÓN

## ¿Qué hace el Pipeline 1?

El Pipeline 1 realiza:
1. ✅ Carga de los 4 archivos CSV desde `data/01_raw/`
2. 📊 Exploración inicial (shape, tipos, estadísticas)
3. ⚠️ Detección de problemas de calidad (nulos, duplicados, etc)
4. 📋 Generación de reporte diagnostico

## Requisitos Previos

Asegúrate de que tienes:
- ✓ Python 3.10+
- ✓ Ambiente virtual activado
- ✓ Dependencias instaladas

### Instalar dependencias

Si aún no las has instalado:

```bash
# Desde el directorio raíz del proyecto
pip install -r requirements.txt
```

**Paquetes necesarios:**
- `kedro~=1.3.0` - Framework de pipelines
- `pandas` - Manipulación de datos
- `openpyxl` - Para archivos Excel
- `matplotlib` - Para visualizaciones
- `seaborn` - Para gráficos

---

## 📍 Ubicación de Archivos

```
Evaluacion_1/
├── src/evaluacion_1/pipelines/
│   └── pipeline_1_data_ingestion/
│       ├── nodes.py              ← Lógica del pipeline
│       ├── pipeline.py           ← Definición del pipeline
│       ├── __init__.py
│       └── README.md             ← Documentación detallada
├── data/
│   ├── 01_raw/                   ← CSV de entrada
│   ├── 04_feature/               ← Pickle de datos cargados
│   └── 08_reporting/             ← JSON con reportes
├── notebooks/
│   └── 01_pipeline_1_analisis.ipynb  ← Análisis interactivo
├── run_pipeline_1.py             ← Script para ejecutar
└── conf/base/catalog.yml         ← Configuración de datasets
```

---

## 🎯 Opción A: Ejecutar desde Terminal

### Opción A1: Ejecutar solo Pipeline 1

```powershell
# Desde el directorio raíz
cd C:\Users\W608-PCXX\Desktop\Evaluacion_1

# Activar ambiente virtual
.\.venv\Scripts\Activate.ps1

# Ejecutar pipeline
kedro run --pipeline=pipeline_1_data_ingestion
```

### Opción A2: Ejecutar un nodo específico

```powershell
# Solo cargar datos
kedro run --node=cargar_datos_raw_node

# Solo exploración
kedro run --node=exploracion_inicial_node

# Solo detección de problemas
kedro run --node=deteccion_problemas_node

# Solo generar reporte
kedro run --node=generar_reporte_node
```

### Opción A3: Ejecutar todos los pipelines

```powershell
kedro run
```

---

## 📓 Opción B: Ejecutar desde Jupyter Notebook

### Paso 1: Abrir Jupyter Lab

```powershell
# Desde el directorio raíz
cd C:\Users\W608-PCXX\Desktop\Evaluacion_1

# Activar ambiente virtual
.\.venv\Scripts\Activate.ps1

# Abrir Jupyter Lab
jupyter lab
```

### Paso 2: Ejecutar Pipeline

En Jupyter, crea una nueva celda y ejecuta:

```python
import os
import sys
os.chdir(r"C:\Users\W608-PCXX\Desktop\Evaluacion_1")
sys.path.insert(0, os.path.join(os.getcwd(), 'src'))

from kedro.framework.session import KedroSession

# Ejecutar pipeline
session = KedroSession.create()
session.run(pipeline_name="pipeline_1_data_ingestion")
```

### Paso 3: Análisis Interactivo

Abre el notebook `notebooks/01_pipeline_1_analisis.ipynb` para:
- Ver gráficos de los datos
- Explorar problemas detectados
- Generar recomendaciones

---

## ✨ Opción C: Script Python Automático

Hemos preparado un script listo para ejecutar:

```powershell
# Desde el directorio raíz
cd C:\Users\W608-PCXX\Desktop\Evaluacion_1

# Activar ambiente virtual
.\.venv\Scripts\Activate.ps1

# Ejecutar script
python run_pipeline_1.py
```

---

## 📊 Archivos de Salida

Después de ejecutar, encontrarás:

### 1. **datos_raw_cargados.pkl**
- Ubicación: `data/04_feature/`
- Contenido: Los 4 DataFrames cargados
- Formato: Pickle (binario, preserva tipos)

### 2. **exploracion_datos_raw.json**
- Ubicación: `data/08_reporting/`
- Contenido: Información de exploración por dataset
- Incluye: shape, dtypes, null_count, null_percentage

```json
{
  "evaluaciones": {
    "shape": [100, 5],
    "dtypes": {...},
    "null_percentage": {...}
  },
  ...
}
```

### 3. **problemas_calidad_detectados.json**
- Ubicación: `data/08_reporting/`
- Contenido: Problemas detectados por dataset
- Incluye: nulos, duplicados, columnas vacías, alertas

```json
{
  "evaluaciones": {
    "nulos": {...},
    "duplicados": 0,
    "columnas_vacias": [],
    "alertas": []
  },
  ...
}
```

### 4. **diagnostico_inicial.json**
- Ubicación: `data/08_reporting/`
- Contenido: Reporte consolidado
- Incluye: exploración + problemas + resumen

---

## 🔍 Interpretar los Resultados

### Salida en Terminal

Verás algo como:

```
============================================================
EXPLORACION: EVALUACIONES
============================================================

📊 Dimensiones: 100 filas × 5 columnas

📋 Tipos de datos:
empleado_id      int64
puntaje_a        float64
...

👀 Primeras 5 filas:
[mostrada la tabla]

📈 Estadísticas descriptivas:
[mostradas las stats]

🔍 Información general:
[mostrada la info]

============================================================
DETECCION DE PROBLEMAS: EVALUACIONES
============================================================

⚠️  VALORES NULOS encontrados:
   - puntaje_a: 5 (5.00%)

✓ FILAS DUPLICADAS: 0

============================================================
📋 RESUMEN DEL REPORTE
============================================================
✓ Datasets cargados: 4
⚠️  Datasets con problemas: 2
🔔 Total de alertas: 3
```

### Qué hacer con los Reportes JSON

**Opción 1: Visualizar en VS Code**
- Abre `data/08_reporting/diagnostico_inicial.json`
- VS Code lo formatea automáticamente

**Opción 2: Cargar en Python**
```python
import json
with open('data/08_reporting/diagnostico_inicial.json', 'r') as f:
    reporte = json.load(f)
print(reporte['resumen'])
```

**Opción 3: Usar el Notebook interactivo**
- Abre `notebooks/01_pipeline_1_analisis.ipynb`
- Verás gráficos y análisis automáticos

---

## ⚠️ Troubleshooting

### Error: "ModuleNotFoundError: No module named 'kedro'"

```powershell
# Instalar dependencias
pip install -r requirements.txt
```

### Error: "Could not find pipeline named 'pipeline_1_data_ingestion'"

```powershell
# Asegúrate de estar en el directorio correcto
cd C:\Users\W608-PCXX\Desktop\Evaluacion_1

# Borra la carpeta __pycache__
rm -Recurse src/evaluacion_1/__pycache__
rm -Recurse src/evaluacion_1/pipelines/__pycache__

# Intenta de nuevo
kedro run --pipeline=pipeline_1_data_ingestion
```

### Error: "FileNotFoundError: data/01_raw/evaluaciones.csv"

- Verifica que los archivos CSV existen en `data/01_raw/`
- Los nombres deben ser exactos (case-sensitive en Linux)

---

## 📚 Documentación Adicional

Para más detalles, consulta:
- `src/evaluacion_1/pipelines/pipeline_1_data_ingestion/README.md` - Documentación técnica
- `src/evaluacion_1/pipelines/pipeline_1_data_ingestion/nodes.py` - Código comentado
- Kedro docs: https://docs.kedro.org/

---

## 🎓 Próximos Pasos

Una vez completado Pipeline 1:
1. ✅ Revisa los reportes JSON
2. ✅ Analiza el notebook interactivo
3. 👉 Crea **Pipeline 2: Data Cleaning** basado en los problemas detectados
4. 👉 Luego **Pipeline 3: Data Transform**
5. 👉 Finalmente **Pipeline 4: Data Validation**

---

**¡Listo! Ahora puedes ejecutar el Pipeline 1. Elige tu opción favorita (A, B o C) y comienza.** 🚀
