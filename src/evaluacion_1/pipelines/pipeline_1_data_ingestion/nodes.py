"""
Pipeline 1: Data Ingestion
Carga de datos RAW, exploración inicial y detección de calidad
"""
import json
import pandas as pd
from typing import Dict, Any


def cargar_datos_raw(
    evaluaciones_raw: pd.DataFrame,
    empleados_raw: pd.DataFrame,
    capacitaciones_raw: pd.DataFrame,
    ausencias_raw: pd.DataFrame,
) -> Dict[str, pd.DataFrame]:
    """
    Carga los 4 archivos CSV desde data/01_raw/
    
    Args:
        evaluaciones_raw: DataFrame de evaluaciones
        empleados_raw: DataFrame de empleados
        capacitaciones_raw: DataFrame de capacitaciones
        ausencias_raw: DataFrame de ausencias
    
    Returns:
        Diccionario con los 4 DataFrames cargados
    """
    datos = {
        "evaluaciones": evaluaciones_raw,
        "empleados": empleados_raw,
        "capacitaciones": capacitaciones_raw,
        "ausencias": ausencias_raw,
    }
    
    print("[OK] Datos RAW cargados correctamente")
    return datos


def exploracion_inicial(datos: Dict[str, pd.DataFrame]) -> Dict[str, Any]:
    """
    Realiza exploración inicial de cada dataset:
    - Shape (filas, columnas)
    - Data types
    - Head (primeras filas)
    - Describe (estadísticas)
    - Info (memoria, nulos)
    
    Args:
        datos: Diccionario con los 4 DataFrames
    
    Returns:
        Diccionario con información de exploración
    """
    exploracion = {}
    
    for nombre, df in datos.items():
        print(f"\n{'='*60}")
        print(f"EXPLORACION: {nombre.upper()}")
        print(f"{'='*60}")
        
        # Shape
        print(f"\n[DATA] Dimensiones: {df.shape[0]} filas x {df.shape[1]} columnas")
        
        # Data types
        print(f"\n[INFO] Tipos de datos:")
        print(df.dtypes)
        
        # Head
        print(f"\n[VIEW] Primeras 5 filas:")
        print(df.head())
        
        # Describe
        print(f"\n[STAT] Estadísticas descriptivas:")
        print(df.describe())
        
        # Info
        print(f"\n[SEARCH] Información general:")
        df.info()
        
        # Almacenar en diccionario
        exploracion[nombre] = {
            "shape": df.shape,
            "dtypes": df.dtypes.to_dict(),
            "columns": list(df.columns),
            "null_count": df.isnull().sum().to_dict(),
            "null_percentage": (df.isnull().sum() / len(df) * 100).to_dict(),
        }
    
    return exploracion


def deteccion_problemas_calidad(
    datos: Dict[str, pd.DataFrame], exploracion: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Detecta problemas de calidad en los datos:
    - Valores nulos
    - Duplicados
    - Tipos de datos inconsistentes
    - Valores faltantes
    
    Args:
        datos: Diccionario con los 4 DataFrames
        exploracion: Información de exploración
    
    Returns:
        Diccionario con problemas detectados
    """
    problemas = {}
    
    for nombre, df in datos.items():
        print(f"\n{'='*60}")
        print(f"DETECCION DE PROBLEMAS: {nombre.upper()}")
        print(f"{'='*60}")
        
        problemas_dataset = {
            "nulos": {},
            "duplicados": 0,
            "columnas_vacias": [],
            "alertas": []
        }
        
        # 1. Valores nulos
        nulos = df.isnull().sum()
        if nulos.sum() > 0:
            print(f"\n[WARN]  VALORES NULOS encontrados:")
            for col in nulos[nulos > 0].index:
                count = nulos[col]
                pct = (count / len(df)) * 100
                problemas_dataset["nulos"][col] = {
                    "cantidad": int(count),
                    "porcentaje": float(pct)
                }
                print(f"   - {col}: {count} ({pct:.2f}%)")
        
        # 2. Duplicados
        duplicados = df.duplicated().sum()
        if duplicados > 0:
            print(f"\n[WARN]  FILAS DUPLICADAS encontradas: {duplicados}")
            problemas_dataset["duplicados"] = int(duplicados)
        
        # 3. Columnas vacías
        for col in df.columns:
            if df[col].isnull().all():
                print(f"\n[WARN]  COLUMNA VACÍA: {col}")
                problemas_dataset["columnas_vacias"].append(col)
        
        # 4. Alertas por tipo de dato
        for col in df.columns:
            if df[col].dtype == "object":
                # Revisar longitud de strings
                max_len = df[col].astype(str).str.len().max()
                if max_len > 1000:
                    alerta = f"Columna '{col}' contiene strings muy largos (max: {max_len} chars)"
                    print(f"\n[WARN]  {alerta}")
                    problemas_dataset["alertas"].append(alerta)
        
        problemas[nombre] = problemas_dataset
    
    return problemas


def generar_reporte_diagnostico(
    exploracion: Dict[str, Any],
    problemas: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Genera un reporte consolidado de diagnóstico inicial
    
    Args:
        exploracion: Información de exploración
        problemas: Problemas detectados
    
    Returns:
        Diccionario con reporte completo
    """
    reporte = {
        "titulo": "REPORTE DE DIAGNOSTICO INICIAL - PIPELINE 1",
        "etapa": "Data Ingestion",
        "exploracion": exploracion,
        "problemas_calidad": problemas,
        "resumen": {
            "datasets_cargados": len(exploracion),
            "datasets_con_problemas": sum(
                1 for p in problemas.values() 
                if p["nulos"] or p["duplicados"] > 0 or p["columnas_vacias"]
            ),
            "total_alertas": sum(
                len(p["alertas"]) for p in problemas.values()
            ),
        }
    }
    
    print(f"\n{'='*60}")
    print("[INFO] RESUMEN DEL REPORTE")
    print(f"{'='*60}")
    print(f"[OK] Datasets cargados: {reporte['resumen']['datasets_cargados']}")
    print(f"[WARN]  Datasets con problemas: {reporte['resumen']['datasets_con_problemas']}")
    print(f"🔔 Total de alertas: {reporte['resumen']['total_alertas']}")
    
    return reporte
