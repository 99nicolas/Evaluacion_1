"""
Pipeline 2: Data Cleaning
Limpieza completa de datos con todas las estrategias requeridas

Requisitos cubiertos:
[OK] Tratamiento de valores nulos
[OK] Eliminación de duplicados
[OK] Corrección de tipos de datos mixtos
[OK] Estandarización de formatos de fecha
[OK] Normalización de strings
[OK] Tratamiento de outliers (Z-score e IQR)
"""
import json
import pandas as pd
import numpy as np
import unicodedata
from typing import Dict, Any, Tuple
from datetime import datetime


def cargar_datos_para_limpieza(
    datos_raw_cargados: Dict[str, pd.DataFrame],
    problemas_calidad_detectados: Dict[str, Any]
) -> Tuple[Dict[str, pd.DataFrame], Dict[str, Any]]:
    """
    Carga datos raw y problemas detectados para procesamiento de limpieza
    
    Args:
        datos_raw_cargados: Los 4 DataFrames cargados
        problemas_calidad_detectados: Problemas a resolver
    
    Returns:
        Tupla con datos y problemas para procesamiento
    """
    print("[OK] Datos cargados para limpieza")
    return datos_raw_cargados, problemas_calidad_detectados


def limpiar_valores_nulos(
    datos: Dict[str, pd.DataFrame],
    problemas: Dict[str, Any]
) -> Dict[str, pd.DataFrame]:
    """
    AD 1.2.1: Maneja valores nulos según la estrategia:
    - Columnas con >50% nulos: eliminar (no recuperables)
    - Columnas con 10-50% nulos: imputar con mediana/moda
    - Columnas con <10% nulos: eliminar filas
    
    Args:
        datos: Diccionario con los 4 DataFrames
        problemas: Problemas detectados
    
    Returns:
        Diccionario con DataFrames sin nulos
    """
    datos_limpios = {}
    
    for nombre, df in datos.items():
        print(f"\n{'='*60}")
        print(f"AD 1.2.1 - LIMPIEZA DE VALORES NULOS: {nombre.upper()}")
        print(f"{'='*60}")
        
        df_limpio = df.copy()
        estrategia_log = {
            "columnas_eliminadas": [],
            "columnas_imputadas": {},
            "filas_eliminadas": 0
        }
        
        nulos = df.isnull().sum()
        
        for col in nulos[nulos > 0].index:
            count = nulos[col]
            pct = (count / len(df)) * 100
            
            # Estrategia 1: Eliminar columna si >50% nulos
            if pct > 50:
                print(f"\n🗑️  Eliminando columna '{col}' ({pct:.1f}% nulos - no recuperable)")
                df_limpio = df_limpio.drop(col, axis=1)
                estrategia_log["columnas_eliminadas"].append(col)
            
            # Estrategia 2: Imputar si 10-50% nulos
            elif 10 <= pct <= 50:
                print(f"\n[DATA] Imputando columna '{col}' ({pct:.1f}% nulos)")
                if df_limpio[col].dtype in ['float64', 'int64']:
                    valor_imputar = df_limpio[col].median()
                    print(f"   -> Usando mediana: {valor_imputar}")
                else:
                    valor_imputar = df_limpio[col].mode()[0] if len(df_limpio[col].mode()) > 0 else "DESCONOCIDO"
                    print(f"   -> Usando moda: {valor_imputar}")
                
                df_limpio[col].fillna(valor_imputar, inplace=True)
                estrategia_log["columnas_imputadas"][col] = str(valor_imputar)
            
            # Estrategia 3: Eliminar filas si <10% nulos
            elif pct < 10:
                print(f"\n[FAIL] Eliminando {count} filas con nulos en '{col}' ({pct:.1f}%)")
                df_limpio = df_limpio.dropna(subset=[col])
                estrategia_log["filas_eliminadas"] += count
        
        if df_limpio.isnull().sum().sum() == 0:
            print(f"\n[OK] {nombre.upper()} limpio de nulos")
        
        datos_limpios[nombre] = df_limpio
    
    return datos_limpios


def estandarizar_fechas_y_strings(
    datos: Dict[str, pd.DataFrame]
) -> Dict[str, pd.DataFrame]:
    """
    AD 1.2.2: Estandariza formatos de fecha y normaliza strings
    
    Procesos:
    - Detecta y convierte columnas de fecha a formato ISO (YYYY-MM-DD)
    - Normaliza strings: minúsculas, sin espacios extra, sin acentos
    
    Args:
        datos: Diccionario con DataFrames
    
    Returns:
        Diccionario con datos estandarizados
    """
    datos_estandarizados = {}
    
    for nombre, df in datos.items():
        print(f"\n{'='*60}")
        print(f"AD 1.2.2 - ESTANDARIZACIÓN: {nombre.upper()}")
        print(f"{'='*60}")
        
        df_std = df.copy()
        cambios = {
            "fechas_convertidas": [],
            "strings_normalizados": []
        }
        
        for col in df_std.columns:
            # Estandarizar fechas
            if df_std[col].dtype == 'object':
                # Intentar detectar y convertir fechas
                try:
                    sample = df_std[col].dropna().astype(str).head()
                    fecha_keywords = ['/', '-', '2024', '2025', '2023', '2022', '2021']
                    
                    if any(keyword in ' '.join(sample) for keyword in fecha_keywords):
                        df_std[col] = pd.to_datetime(
                            df_std[col], 
                            errors='coerce', 
                            infer_datetime_format=True
                        )
                        print(f"\n📅 Fecha convertida: '{col}' -> datetime64[ns] (ISO)")
                        cambios["fechas_convertidas"].append(col)
                        continue
                except Exception as e:
                    pass
                
                # Normalizar strings
                df_std[col] = df_std[col].str.strip()  # Eliminar espacios extra
                df_std[col] = df_std[col].str.lower()  # Minúsculas
                # Remover acentos usando unicodedata
                def remove_accents(text):
                    if pd.isna(text):
                        return text
                    nfkd_form = unicodedata.normalize('NFKD', str(text))
                    return ''.join(c for c in nfkd_form if not unicodedata.combining(c))
                
                df_std[col] = df_std[col].apply(remove_accents)
                
                print(f"\n📝 String normalizado: '{col}' -> minúsculas + sin espacios + sin acentos")
                cambios["strings_normalizados"].append(col)
        
        if not cambios["fechas_convertidas"] and not cambios["strings_normalizados"]:
            print(f"\n[OK] {nombre.upper()} sin cambios necesarios")
        
        datos_estandarizados[nombre] = df_std
    
    return datos_estandarizados


def eliminar_duplicados(
    datos: Dict[str, pd.DataFrame]
) -> Dict[str, pd.DataFrame]:
    """
    AD 1.2.3: Elimina filas duplicadas
    
    Args:
        datos: Diccionario con DataFrames
    
    Returns:
        Diccionario con DataFrames sin duplicados
    """
    datos_sin_duplicados = {}
    
    for nombre, df in datos.items():
        print(f"\n{'='*60}")
        print(f"AD 1.2.3 - ELIMINACION DE DUPLICADOS: {nombre.upper()}")
        print(f"{'='*60}")
        
        duplicados_iniciales = df.duplicated().sum()
        
        if duplicados_iniciales > 0:
            print(f"\n🔄 Eliminando {duplicados_iniciales} filas duplicadas")
            df_sin_dup = df.drop_duplicates()
            filas_eliminadas = len(df) - len(df_sin_dup)
            print(f"   [OK] {filas_eliminadas} filas eliminadas")
        else:
            print(f"\n[OK] {nombre.upper()} sin duplicados")
            df_sin_dup = df
        
        datos_sin_duplicados[nombre] = df_sin_dup
    
    return datos_sin_duplicados


def tratar_outliers(
    datos: Dict[str, pd.DataFrame]
) -> Dict[str, pd.DataFrame]:
    """
    AD 1.2.4: Detecta y trata outliers usando Z-score e IQR
    
    Estrategias:
    - Z-score: detecta valores con |Z| > 3
    - IQR: detecta valores fuera de [Q1 - 1.5*IQR, Q3 + 1.5*IQR]
    - Tratamiento: reemplazar con mediana (más robusto)
    
    Args:
        datos: Diccionario con DataFrames
    
    Returns:
        Diccionario con outliers tratados
    """
    datos_sin_outliers = {}
    
    for nombre, df in datos.items():
        print(f"\n{'='*60}")
        print(f"AD 1.2.4 - TRATAMIENTO DE OUTLIERS: {nombre.upper()}")
        print(f"{'='*60}")
        
        df_limpio = df.copy()
        outliers_log = {
            "z_score": {},
            "iqr": {},
            "total_tratados": 0
        }
        
        # Seleccionar solo columnas numéricas
        numeric_cols = df_limpio.select_dtypes(include=[np.number]).columns
        
        for col in numeric_cols:
            # Método 1: Z-score (|Z| > 3)
            z_scores = np.abs((df_limpio[col] - df_limpio[col].mean()) / df_limpio[col].std())
            outliers_z = z_scores > 3
            n_outliers_z = outliers_z.sum()
            
            if n_outliers_z > 0:
                print(f"\n[DATA] Z-score outliers en '{col}': {n_outliers_z} ({(n_outliers_z/len(df_limpio)*100):.2f}%)")
                mediana = df_limpio[col].median()
                df_limpio.loc[outliers_z, col] = mediana
                print(f"   -> Reemplazados con mediana: {mediana:.2f}")
                
                outliers_log["z_score"][col] = {
                    "cantidad": int(n_outliers_z),
                    "porcentaje": float((n_outliers_z/len(df_limpio)*100)),
                    "estrategia": "Reemplazar con mediana"
                }
                outliers_log["total_tratados"] += n_outliers_z
            
            # Método 2: IQR (Rango Intercuartílico)
            Q1 = df_limpio[col].quantile(0.25)
            Q3 = df_limpio[col].quantile(0.75)
            IQR = Q3 - Q1
            
            outliers_iqr = (df_limpio[col] < Q1 - 1.5*IQR) | (df_limpio[col] > Q3 + 1.5*IQR)
            n_outliers_iqr = outliers_iqr.sum()
            
            if n_outliers_iqr > 0 and n_outliers_iqr != n_outliers_z:
                print(f"\n[DATA] IQR outliers en '{col}': {n_outliers_iqr} ({(n_outliers_iqr/len(df_limpio)*100):.2f}%)")
                mediana = df_limpio[col].median()
                df_limpio.loc[outliers_iqr, col] = mediana
                print(f"   -> Reemplazados con mediana: {mediana:.2f}")
                
                outliers_log["iqr"][col] = {
                    "cantidad": int(n_outliers_iqr),
                    "porcentaje": float((n_outliers_iqr/len(df_limpio)*100)),
                    "estrategia": "Reemplazar con mediana"
                }
                outliers_log["total_tratados"] += n_outliers_iqr
        
        if outliers_log["total_tratados"] == 0:
            print(f"\n[OK] {nombre.upper()} sin outliers detectados")
        
        datos_sin_outliers[nombre] = df_limpio
    
    return datos_sin_outliers


def validar_tipos_datos(
    datos: Dict[str, pd.DataFrame]
) -> Dict[str, pd.DataFrame]:
    """
    AD 1.2.5: Valida y corrige tipos de datos mixtos
    
    Args:
        datos: Diccionario con DataFrames
    
    Returns:
        Diccionario con tipos de datos validados
    """
    datos_validados = {}
    
    for nombre, df in datos.items():
        print(f"\n{'='*60}")
        print(f"AD 1.2.5 - VALIDACION DE TIPOS: {nombre.upper()}")
        print(f"{'='*60}")
        
        df_validado = df.copy()
        cambios = []
        
        for col in df_validado.columns:
            original_dtype = df_validado[col].dtype
            
            # Si es objeto (string), intentar detectar el tipo correcto
            if original_dtype == 'object':
                # Intentar convertir a número
                try:
                    df_validado[col] = pd.to_numeric(df_validado[col], errors='coerce')
                    if df_validado[col].dtype != 'object':
                        print(f"\n📝 '{col}': object -> numeric")
                        cambios.append(f"{col}: object -> numeric")
                        continue
                except:
                    pass
                
                # Intentar convertir a datetime
                try:
                    df_validado[col] = pd.to_datetime(df_validado[col], errors='coerce')
                    if df_validado[col].dtype == 'datetime64[ns]':
                        print(f"\n📝 '{col}': object -> datetime")
                        cambios.append(f"{col}: object -> datetime")
                        continue
                except:
                    pass
        
        if not cambios:
            print(f"\n[OK] {nombre.upper()} tipos validados (sin cambios)")
        
        datos_validados[nombre] = df_validado
    
    return datos_validados


def generar_estadisticas_post_limpieza(
    datos: Dict[str, pd.DataFrame]
) -> Dict[str, Any]:
    """
    Genera estadísticas completas post-limpieza
    
    Args:
        datos: Diccionario con DataFrames limpios
    
    Returns:
        Diccionario con estadísticas
    """
    estadisticas = {}
    
    for nombre, df in datos.items():
        estadisticas[nombre] = {
            "filas": int(df.shape[0]),
            "columnas": int(df.shape[1]),
            "nulos_totales": int(df.isnull().sum().sum()),
            "duplicados": int(df.duplicated().sum()),
            "memoria_mb": float(df.memory_usage(deep=True).sum() / 1024**2),
            "dtypes": df.dtypes.to_dict()
        }
    
    print(f"\n{'='*60}")
    print("[DATA] ESTADISTICAS POST-LIMPIEZA")
    print(f"{'='*60}")
    
    for nombre, stats in estadisticas.items():
        print(f"\n{nombre.upper()}:")
        print(f"  • Filas: {stats['filas']}")
        print(f"  • Columnas: {stats['columnas']}")
        print(f"  • Nulos: {stats['nulos_totales']}")
        print(f"  • Duplicados: {stats['duplicados']}")
        print(f"  • Memoria: {stats['memoria_mb']:.2f} MB")
    
    return estadisticas
