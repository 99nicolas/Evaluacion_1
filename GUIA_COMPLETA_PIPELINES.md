# 🎯 GUÍA COMPLETA: PIPELINES 1, 2, 3, 4

## Descripción General

Este proyecto implementa un flujo completo de análisis de datos en 4 pipelines:

| Pipeline | Nombre | Objetivo | Entrada | Salida |
|----------|--------|----------|---------|--------|
| **1** | Data Ingestion | Cargar y explorar CSV | 4 CSVs raw | Diagnóstico inicial |
| **2** | Data Cleaning | Limpiar problemas | Datos raw | Datos limpios |
| **3** | Data Transform | Integrar y crear features | Datos limpios | Dataset final |
| **4** | Data Validation | Validar calidad | Dataset final | Reportes |

---

## 🚀 Ejecución Rápida

### Opción 1: Ejecutar TODOS los pipelines

```powershell
# Desde el directorio raíz
cd C:\Users\W608-PCXX\Desktop\Evaluacion_1

# Activar ambiente virtual
.\.venv\Scripts\Activate.ps1

# Ejecutar el script maestro
python run_all_pipelines.py
```

### Opción 2: Ejecutar pipelines individuales

```powershell
# Solo Pipeline 1
kedro run --pipeline=pipeline_1_data_ingestion

# Solo Pipeline 2
kedro run --pipeline=pipeline_2_data_cleaning

# Solo Pipeline 3
kedro run --pipeline=pipeline_3_data_transform

# Solo Pipeline 4
kedro run --pipeline=pipeline_4_data_validation
```

### Opción 3: Ejecutar nodos específicos

```powershell
# Dentro de un pipeline específico
kedro run --pipeline=pipeline_2_data_cleaning --node=limpiar_nulos_node
```

---

## 📊 Estructura de Pipelines

```
PIPELINE 1: DATA INGESTION
├── 1.1 Cargar datos RAW
├── 1.2 Exploración inicial
├── 1.3 Detección de problemas
└── 1.4 Generar reporte diagnostico
    ↓
PIPELINE 2: DATA CLEANING
├── 2.1 Cargar datos para limpieza
├── 2.2 Limpiar valores nulos
├── 2.3 Eliminar duplicados
├── 2.4 Validar tipos de datos
└── 2.5 Generar estadísticas post-limpieza
    ↓
PIPELINE 3: DATA TRANSFORM
├── 3.1 Integrar 4 datasets
├── 3.2 Crear features (ingeniería)
├── 3.3 Codificar variables categóricas
└── 3.4 Generar resumen de transformación
    ↓
PIPELINE 4: DATA VALIDATION
├── 4.1 Validar integridad de datos
├── 4.2 Calcular métricas comparativas
├── 4.3 Generar reporte de calidad
└── 4.4 Generar resumen ejecutivo
```

---

## 📁 Archivos de Salida

### Después de Pipeline 1:
```
data/08_reporting/
├── diagnostico_inicial.json          ← Exploración de datos
├── exploracion_datos_raw.json        ← Detalles técnicos
└── problemas_calidad_detectados.json ← Problemas encontrados

data/04_feature/
└── datos_raw_cargados.pkl           ← Datos cargados
```

### Después de Pipeline 2:
```
data/02_intermediate/
├── datos_sin_nulos.pkl              ← Sin valores nulos
├── datos_sin_duplicados.pkl         ← Sin duplicados
└── datos_validados.pkl              ← Tipos validados

data/08_reporting/
└── estadisticas_limpieza.json       ← Estadísticas post-limpieza
```

### Después de Pipeline 3:
```
data/03_primary/
├── dataset_integrado.csv            ← Datasets fusionados
├── dataset_con_features.csv         ← Con nuevas features
├── dataset_codificado.csv           ← Variables codificadas
└── mapeo_codificacion.json          ← Mapeo de códigos

data/08_reporting/
└── resumen_transformacion.json      ← Resumen de cambios
```

### Después de Pipeline 4:
```
data/08_reporting/
├── validacion_final.json            ← Validaciones realizadas
├── metricas_comparativas.json       ← Antes vs después
├── reporte_calidad.json             ← Score de calidad
└── resumen_ejecutivo.json           ← Resumen final
```

---

## 📊 Pipeline 1: Data Ingestion

**Objetivo:** Cargar los 4 CSVs, explorar y detectar problemas iniciales

### Nodos:
1. **cargar_datos_raw_node**: Lee los 4 CSVs
2. **exploracion_inicial_node**: Calcula shape, dtypes, estadísticas
3. **deteccion_problemas_node**: Identifica nulos, duplicados, alertas
4. **generar_reporte_node**: Consolida todo en un reporte

### Ejecución:
```bash
kedro run --pipeline=pipeline_1_data_ingestion
```

### Salida clave:
- `diagnostico_inicial.json` - Resumen ejecutivo

---

## 🧹 Pipeline 2: Data Cleaning

**Objetivo:** Limpiar problemas detectados en Pipeline 1

### Estrategias:
| Problema | Estrategia |
|----------|-----------|
| >50% nulos | Eliminar columna |
| 10-50% nulos | Imputar (mediana/moda) |
| <10% nulos | Eliminar filas |
| Duplicados | Eliminar filas |
| Tipos incorrectos | Convertir |

### Nodos:
1. **cargar_datos_limpieza_node**: Prepara datos
2. **limpiar_nulos_node**: Maneja valores nulos
3. **eliminar_duplicados_node**: Elimina duplicados
4. **validar_tipos_node**: Corrige tipos
5. **estadisticas_limpieza_node**: Calcula metricas

### Ejecución:
```bash
kedro run --pipeline=pipeline_2_data_cleaning
```

### Resultado esperado:
- 0 valores nulos en datos_validados
- 0 duplicados
- Tipos de datos correctos

---

## 🔄 Pipeline 3: Data Transform

**Objetivo:** Integrar datos y crear features para análisis

### Transformaciones:

#### 3.1 Integración
- Merge de empleados + evaluaciones + capacitaciones + ausencias
- Resultado: 1 dataset consolidado

#### 3.2 Feature Engineering
Nuevas features creadas:
- `capacitaciones_por_año` - Ratio de capacitaciones por antigüedad
- `puntaje_promedio` - Promedio de evaluaciones
- `tasa_ausentismo` - Índice de ausencias
- `categoria_desempeño` - Categoría (Bajo/Medio/Alto/Muy Alto)

#### 3.3 Codificación
- Variables categóricas → One-hot encoding (si <10 categorías)
- Variables categóricas → Label encoding (si >10 categorías)

### Nodos:
1. **integrar_datasets_node**: Fusiona 4 datasets
2. **crear_features_node**: Ingeniería de features
3. **codificar_variables_node**: Codifica categóricas
4. **resumen_transform_node**: Calcula cambios

### Ejecución:
```bash
kedro run --pipeline=pipeline_3_data_transform
```

### Salida clave:
- `dataset_codificado.csv` - Dataset final listo para análisis
- `mapeo_codificacion.json` - Referencia de códigos

---

## ✅ Pipeline 4: Data Validation

**Objetivo:** Validar calidad final y generar reportes

### Validaciones:
- ✓ Integridad de datos (shape, nulos, duplicados)
- ✓ Comparación raw vs final
- ✓ Cálculo de score de calidad
- ✓ Identificación de mejoras

### Nodos:
1. **validar_integridad_node**: Valida dataset final
2. **calcular_metricas_node**: Compara raw vs final
3. **generar_reporte_calidad_node**: Genera score de calidad
4. **resumen_ejecutivo_node**: Resumen final

### Ejecución:
```bash
kedro run --pipeline=pipeline_4_data_validation
```

### Score de Calidad (0-100):
- 100 - Datos perfectos
- 80-99 - Datos buenos
- 60-79 - Datos aceptables
- <60 - Datos requieren revisión

---

## 📈 Métricas Clave

Después de ejecutar todos los pipelines, verás:

```
📊 DATOS RAW:
   • Datasets: 4
   • Filas totales: ~400
   • Columnas totales: ~20
   • Nulos: ~50 (variado %)

📊 DATOS FINALES:
   • Filas: ~380
   • Columnas: ~30 (nuevas features)
   • Nulos: 0 (100% limpio)
   • Score de calidad: 85+/100

📈 MEJORAS:
   • Filas ajustadas: ~20
   • Nulos eliminados: ~50
   • Mejora de calidad: 70-90%
```

---

## 🔍 Análisis de Resultados

### Visualizar JSON en VS Code:
```
1. Abre: data/08_reporting/
2. Click derecho en archivo .json
3. "Open Preview" (o Ctrl+Shift+V)
```

### Cargar en Python:
```python
import json

# Cargar reporte
with open('data/08_reporting/diagnostico_inicial.json', 'r') as f:
    reporte = json.load(f)

# Ver contenido
print(reporte['resumen'])
```

### Notebook Interactivo:
```bash
jupyter lab notebooks/01_pipeline_1_analisis.ipynb
```

---

## ⚙️ Configuración

### Dependencias requeridas:
```
kedro~=1.3.0
pandas
openpyxl
matplotlib
seaborn
```

### Instalar:
```bash
pip install -r requirements.txt
```

### Variables de entorno (si es necesario):
Edita `conf/local/` para configuraciones locales

---

## 🐛 Troubleshooting

### Error: "Pipeline not found"
```bash
# Borra cache y reintenta
rm -Recurse src/evaluacion_1/__pycache__
rm -Recurse src/evaluacion_1/pipelines/__pycache__
kedro run --pipeline=pipeline_1_data_ingestion
```

### Error: "No module named 'kedro'"
```bash
# Instala dependencias
pip install -r requirements.txt
```

### Error: "CSV not found"
```bash
# Verifica que existen:
# - data/01_raw/evaluaciones.csv
# - data/01_raw/empleados.csv
# - data/01_raw/capacitaciones.csv
# - data/01_raw/ausencias.csv
```

### Datos no se actualizan
```bash
# Borra outputs anteriores
rm -Recurse data/02_intermediate/*
rm -Recurse data/03_primary/*
rm -Recurse data/08_reporting/*
rm -Recurse data/04_feature/*

# Ejecuta de nuevo
kedro run
```

---

## 📚 Documentación Detallada

- Pipeline 1: `src/evaluacion_1/pipelines/pipeline_1_data_ingestion/README.md`
- Pipeline 2: `src/evaluacion_1/pipelines/pipeline_2_data_cleaning/README.md`
- Pipeline 3: `src/evaluacion_1/pipelines/pipeline_3_data_transform/README.md`
- Pipeline 4: `src/evaluacion_1/pipelines/pipeline_4_data_validation/README.md`

---

## 🎯 Flujo Completo

```
START
  ↓
PIPELINE 1: INGESTION
  ├─ Cargar CSVs
  ├─ Explorar datos
  ├─ Detectar problemas
  └─ Generar diagnóstico
  ↓
PIPELINE 2: CLEANING
  ├─ Limpiar nulos
  ├─ Eliminar duplicados
  ├─ Validar tipos
  └─ Generar estadísticas
  ↓
PIPELINE 3: TRANSFORM
  ├─ Integrar datasets
  ├─ Crear features
  ├─ Codificar variables
  └─ Generar resumen
  ↓
PIPELINE 4: VALIDATION
  ├─ Validar integridad
  ├─ Calcular métricas
  ├─ Generar reporte calidad
  └─ Resumen ejecutivo
  ↓
END - Dataset listo para análisis/modelamiento
```

---

## ✅ Checklist de Ejecución

- [ ] Ambiente virtual activado
- [ ] Dependencias instaladas
- [ ] CSVs en `data/01_raw/`
- [ ] Directorios de salida existen
- [ ] Ejecutar script maestro
- [ ] Revisar reportes JSON
- [ ] Abrir notebook interactivo
- [ ] Validar métricas finales

---

## 🎓 Próximos Pasos

1. **Análisis Exploratorio (EDA)**
   - Visualizaciones de distribuciones
   - Correlaciones entre variables
   - Análisis de tendencias

2. **Modelamiento Predictivo**
   - Modelos de clasificación/regresión
   - Validación cruzada
   - Evaluación de modelos

3. **Dashboards**
   - Visualizaciones interactivas
   - KPIs en tiempo real
   - Reportes ejecutivos

---

**¡Listo para analizar tus datos! 🚀**
