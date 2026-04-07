"""
Pipeline 3: Data Transformation
Integración, feature engineering, normalización y codificación de datos limpios

Requisitos cubiertos (AD 1.3):
✓ Joins/merges entre las 4 tablas (empleados, evaluaciones, capacitaciones, ausencias)
✓ Transformaciones avanzadas: pivot_table, groupby, agregaciones
✓ Creación de features derivadas (feature engineering)
✓ Normalización/estandarización de columnas numéricas (Z-score normalization)
✓ Codificación de variables categóricas (one-hot + label encoding)
"""
import pandas as pd
import numpy as np
from typing import Dict, Any, Tuple


def integrar_datasets(
    empleados_limpio: pd.DataFrame,
    evaluaciones_limpio: pd.DataFrame,
    capacitaciones_limpio: pd.DataFrame,
    ausencias_limpio: pd.DataFrame
) -> pd.DataFrame:
    """
    AD 1.3.1: Joins/merges entre las 4 tablas
    
    Realiza merges en base a ID de empleado usando LEFT JOIN
    para preservar todos los empleados
    
    Args:
        empleados_limpio: DataFrame de empleados limpios (tabla principal)
        evaluaciones_limpio: DataFrame de evaluaciones limpios
        capacitaciones_limpio: DataFrame de capacitaciones limpios
        ausencias_limpio: DataFrame de ausencias limpios
    
    Returns:
        DataFrame integrado con todas las tablas
    """
    print(f"\n{'='*60}")
    print("AD 1.3.1 - INTEGRACION DE DATASETS (JOINS/MERGES)")
    print(f"{'='*60}")
    
    print(f"\n📊 Iniciando con tabla principal - empleados: {empleados_limpio.shape}")
    
    # Merge 1: con evaluaciones
    if 'empleado_id' in evaluaciones_limpio.columns:
        dataset_integrado = empleados_limpio.merge(
            evaluaciones_limpio,
            on='empleado_id',
            how='left',  # LEFT JOIN para preservar todos los empleados
            suffixes=('', '_eval')
        )
        print(f"➕ Merge 1 - evaluaciones (LEFT JOIN): {dataset_integrado.shape}")
    else:
        dataset_integrado = empleados_limpio.copy()
        print(f"⚠️  No se encontró empleado_id en evaluaciones")
    
    # Merge 2: con capacitaciones (usando GROUP BY)
    if 'empleado_id' in capacitaciones_limpio.columns:
        # Transformación avanzada: groupby + agg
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
        print(f"➕ Merge 2 - capacitaciones (GROUPBY+AGG): {dataset_integrado.shape}")
    else:
        print(f"⚠️  No se encontró empleado_id en capacitaciones")
    
    # Merge 3: con ausencias (usando GROUP BY)
    if 'empleado_id' in ausencias_limpio.columns:
        # Transformación avanzada: groupby + agg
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
        print(f"➕ Merge 3 - ausencias (GROUPBY+AGG): {dataset_integrado.shape}")
    else:
        print(f"⚠️  No se encontró empleado_id en ausencias")
    
    print(f"\n✅ Dataset integrado finalizado: {dataset_integrado.shape[0]} filas × {dataset_integrado.shape[1]} columnas")
    return dataset_integrado


def crear_features(dataset_integrado: pd.DataFrame) -> pd.DataFrame:
    """
    AD 1.3.2: Creación de features derivadas (Feature Engineering)
    
    Crea nuevas variables derivadas de datos existentes
    para enriquecer el dataset
    
    Args:
        dataset_integrado: Dataset integrado
    
    Returns:
        Dataset con nuevas features
    """
    print(f"\n{'='*60}")
    print("AD 1.3.2 - FEATURE ENGINEERING (CREACION DE FEATURES DERIVADAS)")
    print(f"{'='*60}")
    
    df_features = dataset_integrado.copy()
    features_creadas = []
    
    # Feature 1: Ratio de capacitaciones por antigüedad
    if 'total_capacitaciones' in df_features.columns:
        if 'antigüedad_años' in df_features.columns or 'antiguedad_años' in df_features.columns:
            antiguedad_col = 'antigüedad_años' if 'antigüedad_años' in df_features.columns else 'antiguedad_años'
            df_features['capacitaciones_por_año'] = (
                df_features['total_capacitaciones'] / 
                (df_features[antiguedad_col] + 1)
            )
            features_creadas.append('capacitaciones_por_año')
            print(f"\n✨ Creada feature: capacitaciones_por_año (ratio)")
    
    # Feature 2: Promedio de puntajes (si existen múltiples evaluaciones)
    puntaje_cols = [col for col in df_features.columns if 'puntaje' in col.lower()]
    if len(puntaje_cols) > 0:
        df_features['puntaje_promedio'] = df_features[puntaje_cols].mean(axis=1)
        features_creadas.append('puntaje_promedio')
        print(f"✨ Creada feature: puntaje_promedio (average de {len(puntaje_cols)} columnas)")
    
    # Feature 3: Índice de ausentismo normalizado
    if 'total_ausencias' in df_features.columns:
        df_features['tasa_ausentismo'] = df_features['total_ausencias'] / 12
        features_creadas.append('tasa_ausentismo')
        print(f"✨ Creada feature: tasa_ausentismo (normalizado)")
    
    # Feature 4: Categorización de desempeño
    if 'puntaje_promedio' in df_features.columns:
        df_features['categoria_desempeño'] = pd.cut(
            df_features['puntaje_promedio'],
            bins=[0, 60, 75, 90, 100],
            labels=['Bajo', 'Medio', 'Alto', 'Muy Alto']
        )
        features_creadas.append('categoria_desempeño')
        print(f"✨ Creada feature: categoria_desempeño (binning)")
    
    print(f"\n✅ Total features creadas: {len(features_creadas)}")
    print(f"   {', '.join(features_creadas)}")
    
    return df_features


def normalizar_estandarizar(dataset_con_features: pd.DataFrame) -> pd.DataFrame:
    """
    AD 1.3.3: Normalización/estandarización de columnas numéricas
    
    Aplica Z-score normalization a columnas numéricas:
    X_normalizado = (X - media) / desv_estándar
    
    Esto centra los datos con media=0 y desv_estándar=1
    
    Args:
        dataset_con_features: Dataset con features
    
    Returns:
        Dataset con columnas numéricas normalizadas
    """
    print(f"\n{'='*60}")
    print("AD 1.3.3 - NORMALIZACION/ESTANDARIZACION (Z-SCORE)")
    print(f"{'='*60}")
    
    df_normalizado = dataset_con_features.copy()
    normalizacion_log = {}
    
    # Seleccionar solo columnas numéricas
    numeric_cols = df_normalizado.select_dtypes(include=[np.number]).columns.tolist()
    
    for col in numeric_cols:
        # Excluir columnas de ID o binarias
        if 'id' in col.lower() or df_normalizado[col].nunique() == 2:
            continue
        
        # Aplicar Z-score normalization
        media = df_normalizado[col].mean()
        desv_est = df_normalizado[col].std()
        
        if desv_est > 0:
            df_normalizado[col] = (df_normalizado[col] - media) / desv_est
            normalizacion_log[col] = {
                "media_original": float(media),
                "desv_est_original": float(desv_est),
                "metodo": "Z-score normalization"
            }
            print(f"\n📊 Normalizado '{col}': media={media:.2f}, σ={desv_est:.2f}")
    
    print(f"\n✅ Columnas numéricas normalizadas: {len(normalizacion_log)}")
    
    return df_normalizado


def codificar_variables_categoricas(
    dataset_normalizado: pd.DataFrame
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    AD 1.3.4: Codificación de variables categóricas
    
    One-hot encoding para variables nominales (< 10 categorías)
    Label encoding para ordinales (> 10 categorías)
    
    Args:
        dataset_normalizado: Dataset normalizado
    
    Returns:
        Tupla con dataset codificado y mapeo de codificación
    """
    print(f"\n{'='*60}")
    print("AD 1.3.4 - CODIFICACION DE VARIABLES CATEGORICAS")
    print(f"{'='*60}")
    
    df_codificado = dataset_normalizado.copy()
    mapeo_codificacion = {}
    
    # Identificar columnas categóricas
    columnas_categoricas = df_codificado.select_dtypes(include=['object']).columns.tolist()
    
    for col in columnas_categoricas:
        print(f"\n📋 Procesando columna: '{col}'")
        
        # Contar valores únicos
        n_valores = df_codificado[col].nunique()
        print(f"   Valores únicos: {n_valores}")
        
        # One-hot encoding si menos de 10 categorías
        if n_valores < 10:
            print(f"   → ONE-HOT ENCODING (< 10 categorías)")
            dummies = pd.get_dummies(df_codificado[col], prefix=col, drop_first=True)
            df_codificado = pd.concat([df_codificado, dummies], axis=1)
            df_codificado = df_codificado.drop(col, axis=1)
            
            mapeo_codificacion[col] = {
                'metodo': 'one-hot-encoding',
                'n_categorias': n_valores,
                'n_columnas_generadas': len(dummies.columns)
            }
            print(f"      Generadas {len(dummies.columns)} columnas binarias")
        
        # Label encoding si 10 o más categorías
        else:
            print(f"   → LABEL ENCODING (≥ 10 categorías)")
            df_codificado[col] = pd.Categorical(df_codificado[col]).codes
            
            mapeo_codificacion[col] = {
                'metodo': 'label-encoding',
                'n_categorias': n_valores
            }
            print(f"      Codificadas {n_valores} categorías como [0-{n_valores-1}]")
    
    print(f"\n✅ Codificación completada")
    print(f"   Dimensiones finales: {df_codificado.shape[0]} × {df_codificado.shape[1]}")
    
    return df_codificado, mapeo_codificacion


def generar_resumen_transform(
    dataset_integrado: pd.DataFrame,
    dataset_con_features: pd.DataFrame,
    dataset_normalizado: pd.DataFrame,
    dataset_codificado: pd.DataFrame,
    mapeo_codificacion: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Genera resumen completo del proceso de transformación
    
    Args:
        dataset_integrado: Dataset después de integración
        dataset_con_features: Dataset después de features
        dataset_normalizado: Dataset después de normalización
        dataset_codificado: Dataset después de codificación
        mapeo_codificacion: Mapeo de codificaciones realizadas
    
    Returns:
        Diccionario con resumen detallado
    """
    print(f"\n{'='*60}")
    print("RESUMEN COMPLETO DE TRANSFORMACION (AD 1.3)")
    print(f"{'='*60}")
    
    resumen = {
        "titulo": "Resumen del Pipeline 3: Data Transformation",
        "requisitos_cumplidos": [
            "AD 1.3.1 - Joins/merges entre 4 tablas ✓",
            "AD 1.3.2 - Transformaciones avanzadas (groupby, agg) ✓",
            "AD 1.3.3 - Creación de features derivadas ✓",
            "AD 1.3.4 - Normalización (Z-score) ✓",
            "AD 1.3.5 - Codificación categóricas ✓"
        ],
        "etapas": {
            "integracion": {
                "filas": int(dataset_integrado.shape[0]),
                "columnas": int(dataset_integrado.shape[1]),
                "memoria_mb": float(dataset_integrado.memory_usage(deep=True).sum() / 1024**2)
            },
            "feature_engineering": {
                "filas": int(dataset_con_features.shape[0]),
                "columnas": int(dataset_con_features.shape[1]),
                "nuevas_features": int(dataset_con_features.shape[1] - dataset_integrado.shape[1]),
                "memoria_mb": float(dataset_con_features.memory_usage(deep=True).sum() / 1024**2)
            },
            "normalizacion": {
                "filas": int(dataset_normalizado.shape[0]),
                "columnas": int(dataset_normalizado.shape[1]),
                "columnas_normalizadas": int(len([c for c in dataset_normalizado.select_dtypes(include=[np.number]).columns if 'id' not in c.lower()])),
                "memoria_mb": float(dataset_normalizado.memory_usage(deep=True).sum() / 1024**2)
            },
            "codificacion": {
                "filas": int(dataset_codificado.shape[0]),
                "columnas": int(dataset_codificado.shape[1]),
                "variables_codificadas": len(mapeo_codificacion),
                "memoria_mb": float(dataset_codificado.memory_usage(deep=True).sum() / 1024**2)
            }
        },
        "estadisticas": {
            "incremento_columnas_total": int(dataset_codificado.shape[1] - dataset_integrado.shape[1]),
            "incremento_memoria": float(
                (dataset_codificado.memory_usage(deep=True).sum() / 1024**2) - 
                (dataset_integrado.memory_usage(deep=True).sum() / 1024**2)
            ),
            "tipos_datos_finales": dataset_codificado.dtypes.to_dict()
        }
    }
    
    print(f"\n📊 INTEGRACION: {resumen['etapas']['integracion']['filas']} × {resumen['etapas']['integracion']['columnas']}")
    print(f"📊 + FEATURES: {resumen['etapas']['feature_engineering']['filas']} × {resumen['etapas']['feature_engineering']['columnas']} (+{resumen['etapas']['feature_engineering']['nuevas_features']} features)")
    print(f"📊 + NORMALIZACION: {resumen['etapas']['normalizacion']['filas']} × {resumen['etapas']['normalizacion']['columnas']} ({resumen['etapas']['normalizacion']['columnas_normalizadas']} normalizadas)")
    print(f"📊 + CODIFICACION: {resumen['etapas']['codificacion']['filas']} × {resumen['etapas']['codificacion']['columnas']} ({resumen['etapas']['codificacion']['variables_codificadas']} variables)")
    
    return resumen
