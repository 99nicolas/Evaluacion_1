# Pipeline 1: Data Ingestion (AD 1.1)

## Descripción
Este pipeline realiza la carga inicial de datos RAW, exploración y detección de problemas de calidad.

## Datos de Entrada
- `data/01_raw/evaluaciones.csv` - Evaluaciones de desempeño
- `data/01_raw/empleados.csv` - Información de empleados
- `data/01_raw/capacitaciones.csv` - Datos de capacitaciones
- `data/01_raw/ausencias.csv` - Registro de ausencias

## Nodos del Pipeline

### 1. `cargar_datos_raw`
Carga los 4 archivos CSV desde `data/01_raw/`

**Entrada:**
- evaluaciones_raw (CSV)
- empleados_raw (CSV)
- capacitaciones_raw (CSV)
- ausencias_raw (CSV)

**Salida:**
- datos_raw_cargados (Pickle)

**Funcionalidad:**
- Carga los 4 DataFrames
- Valida que todos se cargaron correctamente

---

### 2. `exploracion_inicial`
Realiza exploración inicial de cada dataset

**Entrada:**
- datos_raw_cargados (Pickle)

**Salida:**
- exploracion_datos_raw (JSON)

**Funcionalidad:**
- **Shape**: Número de filas y columnas
- **Data Types**: Tipos de datos por columna
- **Head**: Primeras 5 filas
- **Describe**: Estadísticas descriptivas
- **Info**: Información general (memoria, nulos)

**Información Generada:**
```json
{
  "dataset_name": {
    "shape": [filas, columnas],
    "dtypes": {...},
    "columns": [...],
    "null_count": {...},
    "null_percentage": {...}
  }
}
```

---

### 3. `deteccion_problemas_calidad`
Detecta problemas en la calidad de los datos

**Entrada:**
- datos_raw_cargados (Pickle)
- exploracion_datos_raw (JSON)

**Salida:**
- problemas_calidad_detectados (JSON)

**Problemas Detectados:**

1. **Valores Nulos**
   - Cantidad y porcentaje por columna
   
2. **Filas Duplicadas**
   - Total de filas duplicadas
   
3. **Columnas Vacías**
   - Columnas completamente nulas
   
4. **Alertas Especiales**
   - Strings muy largos (>1000 caracteres)
   - Tipos de datos inconsistentes

**Formato de Salida:**
```json
{
  "dataset_name": {
    "nulos": {
      "columna": {
        "cantidad": 10,
        "porcentaje": 5.5
      }
    },
    "duplicados": 0,
    "columnas_vacias": [],
    "alertas": []
  }
}
```

---

### 4. `generar_reporte_diagnostico`
Genera un reporte consolidado de diagnóstico

**Entrada:**
- exploracion_datos_raw (JSON)
- problemas_calidad_detectados (JSON)

**Salida:**
- reporte_diagnostico (JSON)

**Contenido del Reporte:**
```json
{
  "titulo": "REPORTE DE DIAGNOSTICO INICIAL - PIPELINE 1",
  "etapa": "Data Ingestion",
  "exploracion": {...},
  "problemas_calidad": {...},
  "resumen": {
    "datasets_cargados": 4,
    "datasets_con_problemas": X,
    "total_alertas": Y
  }
}
```

---

## Datos de Salida

| Archivo | Ubicación | Tipo | Descripción |
|---------|-----------|------|-------------|
| datos_raw_cargados | data/04_feature/ | Pickle | Los 4 DataFrames cargados |
| exploracion_datos_raw | data/08_reporting/ | JSON | Información de exploración |
| problemas_calidad_detectados | data/08_reporting/ | JSON | Problemas detectados |
| reporte_diagnostico | data/08_reporting/ | JSON | Reporte consolidado |

---

## Ejecución

```bash
# Ejecutar solo este pipeline
kedro run --pipeline=pipeline_1_data_ingestion

# Ejecutar todos los pipelines
kedro run

# Ejecutar solo un nodo específico
kedro run --node=cargar_datos_raw_node
```

---

## Logs y Monitoreo

Durante la ejecución verás:
- ✓ Confirmación de carga de datos
- 📊 Dimensiones de cada dataset
- 📋 Tipos de datos
- 👀 Muestra de primeras filas
- 📈 Estadísticas descriptivas
- 🔍 Información general
- ⚠️ Problemas detectados
- 📋 Resumen final

---

## Próximos Pasos

Los outputs de este pipeline son insumo para:
- **Pipeline 2**: Data Cleaning (usar exploracion_datos_raw y problemas_calidad_detectados)
- **Pipeline 3**: Data Transform (usar datos_raw_cargados como base)

---

## Notas

- Los datos son guardados en formato Pickle para preservar tipos de datos
- El reporte JSON es legible para análisis manual
- Los problemas detectados sirven como base para el plan de limpieza en Pipeline 2
