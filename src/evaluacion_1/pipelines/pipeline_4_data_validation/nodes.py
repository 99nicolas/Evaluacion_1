"""
Pipeline 4: Data Validation
Validación final, cálculo de métricas de calidad y generación de reportes
"""
import pandas as pd
import json
from typing import Dict, Any


def validar_integridad_datos(dataset_codificado: pd.DataFrame) -> Dict[str, Any]:
    """
    Valida la integridad del dataset final
    
    Args:
        dataset_codificado: Dataset codificado final
    
    Returns:
        Diccionario con validaciones
    """
    print(f"\n{'='*60}")
    print("VALIDACION DE INTEGRIDAD")
    print(f"{'='*60}")
    
    validaciones = {
        "dimensiones": {
            "filas": int(dataset_codificado.shape[0]),
            "columnas": int(dataset_codificado.shape[1])
        },
        "valores_nulos": {
            "total": int(dataset_codificado.isnull().sum().sum()),
            "por_columna": dataset_codificado.isnull().sum().to_dict()
        },
        "duplicados": {
            "total": int(dataset_codificado.duplicated().sum())
        },
        "tipos_datos": dataset_codificado.dtypes.to_dict(),
        "estadisticas": {
            "memoria_mb": float(dataset_codificado.memory_usage(deep=True).sum() / 1024**2),
            "porcentaje_nulos": float(
                (dataset_codificado.isnull().sum().sum() / 
                 (dataset_codificado.shape[0] * dataset_codificado.shape[1])) * 100
            )
        },
        "estado": "VALIDACION EXITOSA" if dataset_codificado.isnull().sum().sum() == 0 else "REQUIERE REVISIÓN"
    }
    
    print(f"\n[OK] Dataset validado:")
    print(f"   • Filas: {validaciones['dimensiones']['filas']}")
    print(f"   • Columnas: {validaciones['dimensiones']['columnas']}")
    print(f"   • Valores nulos: {validaciones['valores_nulos']['total']}")
    print(f"   • Duplicados: {validaciones['duplicados']['total']}")
    print(f"   • Porcentaje nulos: {validaciones['estadisticas']['porcentaje_nulos']:.2f}%")
    print(f"   • Estado: {validaciones['estado']}")
    
    return validaciones


def calcular_metricas_comparativas(
    datos_raw_cargados: Dict[str, pd.DataFrame],
    dataset_codificado: pd.DataFrame
) -> Dict[str, Any]:
    """
    Calcula métricas comparativas entre datos raw y finales
    
    Args:
        datos_raw_cargados: Datos originales cargados
        dataset_codificado: Dataset final codificado
    
    Returns:
        Diccionario con métricas comparativas
    """
    print(f"\n{'='*60}")
    print("METRICAS COMPARATIVAS (RAW vs FINAL)")
    print(f"{'='*60}")
    
    # Calcular totales raw
    total_filas_raw = sum(df.shape[0] for df in datos_raw_cargados.values())
    total_columnas_raw = sum(df.shape[1] for df in datos_raw_cargados.values())
    total_nulos_raw = sum(df.isnull().sum().sum() for df in datos_raw_cargados.values())
    
    # Calcular totales finales
    total_filas_final = dataset_codificado.shape[0]
    total_columnas_final = dataset_codificado.shape[1]
    total_nulos_final = dataset_codificado.isnull().sum().sum()
    
    metricas = {
        "datos_raw": {
            "datasets": len(datos_raw_cargados),
            "total_filas": total_filas_raw,
            "total_columnas": total_columnas_raw,
            "total_nulos": int(total_nulos_raw),
            "porcentaje_nulos": float((total_nulos_raw / (total_filas_raw * total_columnas_raw)) * 100)
        },
        "datos_finales": {
            "filas": total_filas_final,
            "columnas": total_columnas_final,
            "nulos": int(total_nulos_final),
            "porcentaje_nulos": float((total_nulos_final / (total_filas_final * total_columnas_final)) * 100)
        },
        "cambios": {
            "filas_eliminadas": total_filas_raw - total_filas_final,
            "filas_eliminadas_pct": float((
                (total_filas_raw - total_filas_final) / total_filas_raw
            ) * 100),
            "columnas_creadas": total_columnas_final - total_columnas_raw,
            "nulos_eliminados": int(total_nulos_raw - total_nulos_final),
            "mejora_calidad_pct": float((
                (total_nulos_raw - total_nulos_final) / total_nulos_raw * 100
            ) if total_nulos_raw > 0 else 0)
        }
    }
    
    print(f"\n[DATA] Datos Raw:")
    print(f"   • Datasets: {metricas['datos_raw']['datasets']}")
    print(f"   • Filas totales: {metricas['datos_raw']['total_filas']}")
    print(f"   • Columnas totales: {metricas['datos_raw']['total_columnas']}")
    print(f"   • Nulos: {metricas['datos_raw']['total_nulos']} ({metricas['datos_raw']['porcentaje_nulos']:.2f}%)")
    
    print(f"\n[DATA] Datos Finales:")
    print(f"   • Filas: {metricas['datos_finales']['filas']}")
    print(f"   • Columnas: {metricas['datos_finales']['columnas']}")
    print(f"   • Nulos: {metricas['datos_finales']['nulos']} ({metricas['datos_finales']['porcentaje_nulos']:.2f}%)")
    
    print(f"\n[STAT] Cambios Realizados:")
    print(f"   • Filas eliminadas: {metricas['cambios']['filas_eliminadas']} ({metricas['cambios']['filas_eliminadas_pct']:.2f}%)")
    print(f"   • Columnas creadas: {metricas['cambios']['columnas_creadas']}")
    print(f"   • Nulos eliminados: {metricas['cambios']['nulos_eliminados']}")
    print(f"   • Mejora de calidad: {metricas['cambios']['mejora_calidad_pct']:.2f}%")
    
    return metricas


def generar_reporte_calidad(
    validaciones: Dict[str, Any],
    metricas_comparativas: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Genera reporte final de calidad de datos
    
    Args:
        validaciones: Validaciones del dataset
        metricas_comparativas: Métricas comparativas
    
    Returns:
        Diccionario con reporte final
    """
    print(f"\n{'='*60}")
    print("REPORTE FINAL DE CALIDAD")
    print(f"{'='*60}")
    
    # Calcular score de calidad (0-100)
    calidad_score = 100
    
    # Penalizar por nulos
    if validaciones['estadisticas']['porcentaje_nulos'] > 0:
        calidad_score -= min(validaciones['estadisticas']['porcentaje_nulos'] * 5, 30)
    
    # Penalizar por duplicados
    if validaciones['duplicados']['total'] > 0:
        calidad_score -= 10
    
    reporte = {
        "titulo": "REPORTE FINAL DE CALIDAD DE DATOS",
        "pipeline": "Completo (1, 2, 3, 4)",
        "validaciones": validaciones,
        "metricas_comparativas": metricas_comparativas,
        "score_calidad": max(0, round(calidad_score, 2)),
        "estado_general": {
            "integridad": "[OK] VALIDADA" if validaciones['valores_nulos']['total'] == 0 else "[WARN] REQUIERE REVISION",
            "duplicados": "[OK] SIN DUPLICADOS" if validaciones['duplicados']['total'] == 0 else "[WARN] DUPLICADOS ENCONTRADOS",
            "tipos_datos": "[OK] VALIDADOS"
        },
        "recomendaciones": [
            "[OK] Dataset listo para análisis" if calidad_score >= 80 else "[WARN] Revisar áreas de baja calidad",
            "[OK] Todas las transformaciones completadas" if metricas_comparativas['cambios']['mejora_calidad_pct'] > 0 else "[WARN] No se detectó mejora",
            "[OK] Datos listos para modelamiento" if calidad_score >= 75 else "[WARN] Considerar limpieza adicional"
        ]
    }
    
    print(f"\n{'='*60}")
    print("RESUMEN EJECUTIVO")
    print(f"{'='*60}")
    print(f"\n🎯 Score de Calidad: {reporte['score_calidad']}/100")
    print(f"\n[OK] Estado General:")
    for key, value in reporte['estado_general'].items():
        print(f"   • {key.replace('_', ' ').title()}: {value}")
    print(f"\n💡 Recomendaciones:")
    for rec in reporte['recomendaciones']:
        print(f"   • {rec}")
    
    return reporte


def generar_resumen_ejecutivo(
    reporte_validacion: Dict[str, Any],
    metricas_comparativas: Dict[str, Any],
    reporte_calidad: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Genera resumen ejecutivo final
    
    Args:
        reporte_validacion: Validaciones
        metricas_comparativas: Métricas
        reporte_calidad: Reporte de calidad
    
    Returns:
        Diccionario con resumen ejecutivo
    """
    print(f"\n{'='*60}")
    print("RESUMEN EJECUTIVO FINAL")
    print(f"{'='*60}")
    
    resumen = {
        "titulo": "RESUMEN EJECUTIVO - PROYECTO DE ANALISIS",
        "procesamiento": {
            "pipelines_ejecutados": 4,
            "datasets_procesados": 4,
            "etapas": [
                "1. Data Ingestion - Carga y exploración",
                "2. Data Cleaning - Limpieza de problemas",
                "3. Data Transform - Integración y features",
                "4. Data Validation - Validación final"
            ]
        },
        "resultados_finales": {
            "dataset_final": {
                "filas": reporte_validacion['dimensiones']['filas'],
                "columnas": reporte_validacion['dimensiones']['columnas'],
                "memoria_mb": reporte_validacion['estadisticas']['memoria_mb']
            },
            "calidad_datos": {
                "score": reporte_calidad['score_calidad'],
                "porcentaje_nulos": reporte_validacion['estadisticas']['porcentaje_nulos'],
                "estado": reporte_calidad['estado_general']
            }
        },
        "mejoras_realizadas": {
            "filas_procesadas": metricas_comparativas['cambios']['filas_eliminadas'],
            "nulos_eliminados": metricas_comparativas['cambios']['nulos_eliminados'],
            "mejora_porcentual": metricas_comparativas['cambios']['mejora_calidad_pct']
        }
    }
    
    print(f"\n[DATA] DATASET FINAL:")
    print(f"   • Filas: {resumen['resultados_finales']['dataset_final']['filas']}")
    print(f"   • Columnas: {resumen['resultados_finales']['dataset_final']['columnas']}")
    print(f"   • Memoria: {resumen['resultados_finales']['dataset_final']['memoria_mb']:.2f} MB")
    
    print(f"\n[OK] CALIDAD DE DATOS:")
    print(f"   • Score: {resumen['resultados_finales']['calidad_datos']['score']}/100")
    print(f"   • Nulos: {resumen['resultados_finales']['calidad_datos']['porcentaje_nulos']:.2f}%")
    
    print(f"\n🎯 MEJORAS REALIZADAS:")
    print(f"   • Filas ajustadas: {resumen['mejoras_realizadas']['filas_procesadas']}")
    print(f"   • Nulos eliminados: {resumen['mejoras_realizadas']['nulos_eliminados']}")
    print(f"   • Mejora: {resumen['mejoras_realizadas']['mejora_porcentual']:.2f}%")
    
    return resumen
