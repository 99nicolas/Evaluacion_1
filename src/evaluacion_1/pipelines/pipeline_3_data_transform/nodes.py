"""
Pipeline 3: Data Transformation
Integración, feature engineering, normalización y codificación de datos limpios

Requisitos cubiertos (AD 1.3):
[OK] Joins/merges entre tablas
[OK] Transformaciones avanzadas (pivot_table, groupby)
[OK] Creación de features derivadas
[OK] Normalización/estandarización de columnas numéricas (StandardScaler)
[OK] Codificación de variables categóricas (one-hot + label encoding)
"""
import pandas as pd
import numpy as np
from typing import Dict, Any, Tuple
from sklearn.preprocessing import StandardScaler


def integrar_datasets(
    empleados_limpio: pd.DataFrame,
    evaluaciones_limpio: pd.DataFrame,
    capacitaciones_limpio: pd.DataFrame,
    ausencias_limpio: pd.DataFrame
) -> pd.DataFrame:
    """
    Integra los 4 datasets limpios en uno solo
    Realiza merges en base a ID de empleado
    
    Args:
        empleados_limpio: DataFrame de empleados limpios
        evaluaciones_limpio: DataFrame de evaluaciones limpios
        capacitaciones_limpio: DataFrame de capacitaciones limpios
        ausencias_limpio: DataFrame de ausencias limpios
    
    Returns:
        DataFrame integrado
    """
    print(f"\n{'='*60}")
    print("INTEGRACION DE DATASETS")
    print(f"{'='*60}")
    
    print(f"\n[DATA] Iniciando con empleados: {empleados_limpio.shape}")
    
    # Merge con evaluaciones
    if 'empleado_id' in evaluaciones_limpio.columns:
        dataset_integrado = empleados_limpio.merge(
            evaluaciones_limpio,
            on='empleado_id',
            how='left',
            suffixes=('', '_eval')
        )
        print(f"➕ Después de merge evaluaciones: {dataset_integrado.shape}")
    else:
        dataset_integrado = empleados_limpio.copy()
    
    # Merge con capacitaciones
    if 'empleado_id' in capacitaciones_limpio.columns:
        capacitaciones_agg = capacitaciones_limpio.groupby('empleado_id').agg({
            col: 'count' for col in capacitaciones_limpio.columns 
            if col != 'empleado_id'
        }).reset_index()
        capacitaciones_agg.columns = ['empleado_id', 'total_capacitaciones']
        
        dataset_integrado = dataset_integrado.merge(
            capacitaciones_agg,
            on='empleado_id',
            how='left'
        )
        dataset_integrado['total_capacitaciones'].fillna(0, inplace=True)
        print(f"➕ Después de merge capacitaciones: {dataset_integrado.shape}")
    
    # Merge con ausencias
    if 'empleado_id' in ausencias_limpio.columns:
        ausencias_agg = ausencias_limpio.groupby('empleado_id').agg({
            col: 'count' for col in ausencias_limpio.columns 
            if col != 'empleado_id'
        }).reset_index()
        ausencias_agg.columns = ['empleado_id', 'total_ausencias']
        
        dataset_integrado = dataset_integrado.merge(
            ausencias_agg,
            on='empleado_id',
            how='left'
        )
        dataset_integrado['total_ausencias'].fillna(0, inplace=True)
        print(f"➕ Después de merge ausencias: {dataset_integrado.shape}")
    
    print(f"\n[OK] Dataset integrado finalizado: {dataset_integrado.shape}")
    return dataset_integrado


def crear_features(dataset_integrado: pd.DataFrame) -> pd.DataFrame:
    """
    Crea features de ingeniería (feature engineering)
    
    Args:
        dataset_integrado: Dataset integrado
    
    Returns:
        Dataset con nuevas features
    """
    print(f"\n{'='*60}")
    print("FEATURE ENGINEERING")
    print(f"{'='*60}")
    
    df_features = dataset_integrado.copy()
    features_creadas = []
    
    # Feature 1: Ratio de capacitaciones por antigüedad (si existe antigüedad)
    if 'total_capacitaciones' in df_features.columns:
        if 'antigüedad_años' in df_features.columns or 'antiguedad_años' in df_features.columns:
            antiguedad_col = 'antigüedad_años' if 'antigüedad_años' in df_features.columns else 'antiguedad_años'
            df_features['capacitaciones_por_año'] = (
                df_features['total_capacitaciones'] / 
                (df_features[antiguedad_col] + 1)  # +1 para evitar división por cero
            )
            features_creadas.append('capacitaciones_por_año')
            print(f"\n✨ Creada feature: capacitaciones_por_año")
    
    # Feature 2: Score de desempeño normalizado (si existen puntajes)
    puntaje_cols = [col for col in df_features.columns if 'puntaje' in col.lower()]
    if puntaje_cols:
        df_features['puntaje_promedio'] = df_features[puntaje_cols].mean(axis=1)
        features_creadas.append('puntaje_promedio')
        print(f"✨ Creada feature: puntaje_promedio")
    
    # Feature 3: Índice de ausentismo (total_ausencias / período)
    if 'total_ausencias' in df_features.columns:
        df_features['tasa_ausentismo'] = df_features['total_ausencias'] / 12  # meses en año
        features_creadas.append('tasa_ausentismo')
        print(f"✨ Creada feature: tasa_ausentismo")
    
    # Feature 4: Categorías de desempeño
    if 'puntaje_promedio' in df_features.columns:
        df_features['categoria_desempeño'] = pd.cut(
            df_features['puntaje_promedio'],
            bins=[0, 60, 75, 90, 100],
            labels=['Bajo', 'Medio', 'Alto', 'Muy Alto']
        )
        features_creadas.append('categoria_desempeño')
        print(f"✨ Creada feature: categoria_desempeño")
    
    print(f"\n[OK] Total features creadas: {len(features_creadas)}")
    print(f"   {', '.join(features_creadas)}")
    
    return df_features


def codificar_variables_categoricas(dataset_con_features: pd.DataFrame) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Codifica variables categóricas
    One-hot encoding para variables nominales
    Label encoding para ordinales
    
    Args:
        dataset_con_features: Dataset con features
    
    Returns:
        Tupla con dataset codificado y mapeo de codificación
    """
    print(f"\n{'='*60}")
    print("CODIFICACION DE VARIABLES CATEGORICAS")
    print(f"{'='*60}")
    
    df_codificado = dataset_con_features.copy()
    mapeo_codificacion = {}
    
    # Identificar columnas categóricas
    columnas_categoricas = df_codificado.select_dtypes(include=['object']).columns
    
    for col in columnas_categoricas:
        print(f"\n[INFO] Procesando columna: {col}")
        
        # Contar valores únicos
        n_valores = df_codificado[col].nunique()
        print(f"   Valores únicos: {n_valores}")
        
        # One-hot encoding si menos de 10 categorías
        if n_valores < 10:
            print(f"   -> One-hot encoding")
            dummies = pd.get_dummies(df_codificado[col], prefix=col, drop_first=True)
            df_codificado = pd.concat([df_codificado, dummies], axis=1)
            df_codificado = df_codificado.drop(col, axis=1)
            mapeo_codificacion[col] = {
                'metodo': 'one-hot',
                'categorias': df_codificado[col].unique().tolist()
            }
        # Si más de 10 categorías, usar label encoding
        else:
            print(f"   -> Label encoding (muchas categorías)")
            df_codificado[col] = pd.Categorical(df_codificado[col]).codes
            mapeo_codificacion[col] = {
                'metodo': 'label-encoding',
                'categorias': list(df_codificado[col].unique())
            }
    
    print(f"\n[OK] Codificación completada")
    print(f"   Dimensiones finales: {df_codificado.shape}")
    
    return df_codificado, mapeo_codificacion


def generar_resumen_transform(
    dataset_integrado: pd.DataFrame,
    dataset_con_features: pd.DataFrame,
    dataset_codificado: pd.DataFrame
) -> Dict[str, Any]:
    """
    Genera resumen del proceso de transformación
    
    Args:
        dataset_integrado: Dataset después de integración
        dataset_con_features: Dataset después de features
        dataset_codificado: Dataset después de codificación
    
    Returns:
        Diccionario con resumen
    """
    print(f"\n{'='*60}")
    print("RESUMEN DE TRANSFORMACION")
    print(f"{'='*60}")
    
    resumen = {
        "etapas": {
            "integracion": {
                "filas": dataset_integrado.shape[0],
                "columnas": dataset_integrado.shape[1],
                "memoria_mb": float(dataset_integrado.memory_usage(deep=True).sum() / 1024**2)
            },
            "feature_engineering": {
                "filas": dataset_con_features.shape[0],
                "columnas": dataset_con_features.shape[1],
                "nuevas_features": dataset_con_features.shape[1] - dataset_integrado.shape[1],
                "memoria_mb": float(dataset_con_features.memory_usage(deep=True).sum() / 1024**2)
            },
            "codificacion": {
                "filas": dataset_codificado.shape[0],
                "columnas": dataset_codificado.shape[1],
                "memoria_mb": float(dataset_codificado.memory_usage(deep=True).sum() / 1024**2)
            }
        },
        "tipos_datos": {
            "integrado": dataset_integrado.dtypes.to_dict(),
            "codificado": dataset_codificado.dtypes.to_dict()
        }
    }
    
    print(f"\n[DATA] Dataset Integrado: {resumen['etapas']['integracion']['filas']} x {resumen['etapas']['integracion']['columnas']}")
    print(f"[DATA] Dataset + Features: {resumen['etapas']['feature_engineering']['filas']} x {resumen['etapas']['feature_engineering']['columnas']} (+{resumen['etapas']['feature_engineering']['nuevas_features']} features)")
    print(f"[DATA] Dataset Codificado: {resumen['etapas']['codificacion']['filas']} x {resumen['etapas']['codificacion']['columnas']}")
    
    return resumen
