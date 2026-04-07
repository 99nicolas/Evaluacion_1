"""
Pipeline 2: Data Cleaning
Limpieza de datos basada en problemas detectados en Pipeline 1
"""
import json
import pandas as pd
from typing import Dict, Any, Tuple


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
    print("✓ Datos cargados para limpieza")
    return datos_raw_cargados, problemas_calidad_detectados


def limpiar_valores_nulos(
    datos: Dict[str, pd.DataFrame],
    problemas: Dict[str, Any]
) -> Dict[str, pd.DataFrame]:
    """
    Maneja valores nulos según la estrategia:
    - Columnas con >50% nulos: eliminar
    - Columnas con 10-50% nulos: imputar con mediana/moda
    - Columnas con <10% nulos: imputar o eliminar filas
    
    Args:
        datos: Diccionario con los 4 DataFrames
        problemas: Problemas detectados
    
    Returns:
        Diccionario con DataFrames sin nulos
    """
    datos_limpios = {}
    
    for nombre, df in datos.items():
        print(f"\n{'='*60}")
        print(f"LIMPIEZA DE NULOS: {nombre.upper()}")
        print(f"{'='*60}")
        
        df_limpio = df.copy()
        estrategia = {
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
                print(f"\n🗑️  Eliminando columna '{col}' ({pct:.1f}% nulos)")
                df_limpio = df_limpio.drop(col, axis=1)
                estrategia["columnas_eliminadas"].append(col)
            
            # Estrategia 2: Imputar si 10-50% nulos
            elif 10 <= pct <= 50:
                print(f"\n📊 Imputando columna '{col}' ({pct:.1f}% nulos)")
                if df_limpio[col].dtype in ['float64', 'int64']:
                    valor_imputar = df_limpio[col].median()
                    print(f"   → Usando mediana: {valor_imputar}")
                else:
                    valor_imputar = df_limpio[col].mode()[0] if len(df_limpio[col].mode()) > 0 else "DESCONOCIDO"
                    print(f"   → Usando moda: {valor_imputar}")
                
                df_limpio[col].fillna(valor_imputar, inplace=True)
                estrategia["columnas_imputadas"][col] = str(valor_imputar)
            
            # Estrategia 3: Eliminar filas si <10% nulos
            elif pct < 10:
                print(f"\n❌ Eliminando {count} filas con nulos en '{col}' ({pct:.1f}%)")
                df_limpio = df_limpio.dropna(subset=[col])
                estrategia["filas_eliminadas"] += count
        
        # Verificar resultado
        if df_limpio.isnull().sum().sum() == 0:
            print(f"\n✅ {nombre.upper()} limpio de nulos")
        
        datos_limpios[nombre] = df_limpio
    
    return datos_limpios


def eliminar_duplicados(
    datos: Dict[str, pd.DataFrame]
) -> Dict[str, pd.DataFrame]:
    """
    Elimina filas duplicadas
    
    Args:
        datos: Diccionario con DataFrames
    
    Returns:
        Diccionario con DataFrames sin duplicados
    """
    datos_sin_duplicados = {}
    
    for nombre, df in datos.items():
        print(f"\n{'='*60}")
        print(f"ELIMINACION DE DUPLICADOS: {nombre.upper()}")
        print(f"{'='*60}")
        
        duplicados_iniciales = df.duplicated().sum()
        
        if duplicados_iniciales > 0:
            print(f"\n🔄 Eliminando {duplicados_iniciales} filas duplicadas")
            df_sin_dup = df.drop_duplicates()
            filas_eliminadas = len(df) - len(df_sin_dup)
            print(f"   ✅ {filas_eliminadas} filas eliminadas")
        else:
            print(f"\n✅ {nombre.upper()} sin duplicados")
            df_sin_dup = df
        
        datos_sin_duplicados[nombre] = df_sin_dup
    
    return datos_sin_duplicados


def validar_tipos_datos(
    datos: Dict[str, pd.DataFrame]
) -> Dict[str, pd.DataFrame]:
    """
    Valida y corrige tipos de datos
    
    Args:
        datos: Diccionario con DataFrames
    
    Returns:
        Diccionario con tipos de datos validados
    """
    datos_validados = {}
    
    for nombre, df in datos.items():
        print(f"\n{'='*60}")
        print(f"VALIDACION DE TIPOS: {nombre.upper()}")
        print(f"{'='*60}")
        
        df_validado = df.copy()
        cambios = []
        
        # Intentar convertir columnas específicas
        for col in df_validado.columns:
            original_dtype = df_validado[col].dtype
            
            # Si es objeto (string), intentar detectar el tipo correcto
            if original_dtype == 'object':
                # Intentar convertir a número
                try:
                    df_validado[col] = pd.to_numeric(df_validado[col], errors='coerce')
                    if df_validado[col].dtype != 'object':
                        print(f"\n📝 '{col}': object → numeric")
                        cambios.append(f"{col}: object → numeric")
                        continue
                except:
                    pass
                
                # Intentar convertir a datetime
                try:
                    df_validado[col] = pd.to_datetime(df_validado[col], errors='coerce')
                    if df_validado[col].dtype == 'datetime64[ns]':
                        print(f"\n📝 '{col}': object → datetime")
                        cambios.append(f"{col}: object → datetime")
                        continue
                except:
                    pass
        
        if not cambios:
            print(f"\n✅ {nombre.upper()} tipos validados (sin cambios)")
        
        datos_validados[nombre] = df_validado
    
    return datos_validados


def generar_estadisticas_post_limpieza(
    datos: Dict[str, pd.DataFrame]
) -> Dict[str, Any]:
    """
    Genera estadísticas post-limpieza
    
    Args:
        datos: Diccionario con DataFrames limpios
    
    Returns:
        Diccionario con estadísticas
    """
    estadisticas = {}
    
    for nombre, df in datos.items():
        estadisticas[nombre] = {
            "filas": df.shape[0],
            "columnas": df.shape[1],
            "nulos_totales": int(df.isnull().sum().sum()),
            "duplicados": int(df.duplicated().sum()),
            "memoria_mb": float(df.memory_usage(deep=True).sum() / 1024**2),
            "dtypes": df.dtypes.to_dict()
        }
    
    print(f"\n{'='*60}")
    print("📊 ESTADISTICAS POST-LIMPIEZA")
    print(f"{'='*60}")
    
    for nombre, stats in estadisticas.items():
        print(f"\n{nombre.upper()}:")
        print(f"  • Filas: {stats['filas']}")
        print(f"  • Columnas: {stats['columnas']}")
        print(f"  • Nulos: {stats['nulos_totales']}")
        print(f"  • Duplicados: {stats['duplicados']}")
        print(f"  • Memoria: {stats['memoria_mb']:.2f} MB")
    
    return estadisticas
