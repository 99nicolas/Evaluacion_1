"""
Script maestro: Ejecuta todos los pipelines (1-4) de manera directa
"""
import sys
import os
import json
from pathlib import Path
import pandas as pd
import numpy as np

# Set up path
project_path = Path(r"C:\Users\W608-PCXX\Desktop\Evaluacion_1")
os.chdir(project_path)
sys.path.insert(0, str(project_path / "src"))

def print_section(title):
    """Print a section header"""
    print(f"\n{'='*70}")
    print(f"[{title}]".center(70))
    print('='*70 + "\n")

def save_json(filepath, data):
    """Save data as JSON"""
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2, default=str)
    print(f"[SAVED] {filepath}")

def main():
    """Execute all pipelines"""
    
    print_section("PROYECTO: ANALISIS DE DATOS DE EMPLEADOS")
    print("Ejecutando 4 pipelines secuencialmente...\n")
    
    try:
        # Load raw data
        data_path = project_path / "data" / "01_raw"
        
        print("[LOADING] Reading CSV files...")
        evaluaciones_raw = pd.read_csv(data_path / "evaluaciones.csv")
        empleados_raw = pd.read_csv(data_path / "empleados.csv")
        capacitaciones_raw = pd.read_csv(data_path / "capacitaciones.csv")
        ausencias_raw = pd.read_csv(data_path / "ausencias.csv")
        print("[OK] All raw data loaded\n")
        
        # ==================== PIPELINE 1: DATA INGESTION ====================
        print_section("PIPELINE 1: DATA INGESTION")
        
        from evaluacion_1.pipelines.pipeline_1_data_ingestion.nodes import (
            cargar_datos_raw,
            exploracion_inicial,
            deteccion_problemas_calidad,
            generar_reporte_diagnostico,
        )
        
        datos_cargados = cargar_datos_raw(evaluaciones_raw, empleados_raw, capacitaciones_raw, ausencias_raw)
        exploracion = exploracion_inicial(datos_cargados)
        problemas = deteccion_problemas_calidad(datos_cargados, exploracion)
        reporte_p1 = generar_reporte_diagnostico(datos_cargados, problemas)
        
        save_json(project_path / "data" / "08_reporting" / "diagnostico_inicial.json", reporte_p1)
        print("[OK] Pipeline 1 completed\n")
        
        # ==================== PIPELINE 2: DATA CLEANING ====================
        print_section("PIPELINE 2: DATA CLEANING")
        
        from evaluacion_1.pipelines.pipeline_2_data_cleaning.nodes import (
            cargar_datos_para_limpieza,
            limpiar_valores_nulos,
            estandarizar_fechas_y_strings,
            eliminar_duplicados,
            tratar_outliers,
            validar_tipos_datos,
            generar_estadisticas_post_limpieza,
        )
        
        datos_para_limpiar, problemas_para_resolver = cargar_datos_para_limpieza(datos_cargados, problemas)
        datos_sin_nulos = limpiar_valores_nulos(datos_para_limpiar, problemas_para_resolver)
        datos_estandarizados = estandarizar_fechas_y_strings(datos_sin_nulos)
        datos_sin_duplicados = eliminar_duplicados(datos_estandarizados)
        datos_sin_outliers = tratar_outliers(datos_sin_duplicados)
        datos_tipos_validos = validar_tipos_datos(datos_sin_outliers)
        estadisticas_p2 = generar_estadisticas_post_limpieza(datos_tipos_validos, problemas_para_resolver)
        
        save_json(project_path / "data" / "08_reporting" / "estadisticas_limpieza.json", estadisticas_p2)
        print("[OK] Pipeline 2 completed\n")
        
        # ==================== PIPELINE 3: DATA TRANSFORM ====================
        print_section("PIPELINE 3: DATA TRANSFORM")
        
        from evaluacion_1.pipelines.pipeline_3_data_transform.nodes import (
            integrar_datasets,
            crear_features,
            normalizar_estandarizar,
            codificar_variables_categoricas,
            generar_resumen_transform,
        )
        
        # Get cleaned datasets
        empleados_limpio = datos_tipos_validos["empleados"]
        evaluaciones_limpio = datos_tipos_validos["evaluaciones"]
        capacitaciones_limpio = datos_tipos_validos["capacitaciones"]
        ausencias_limpio = datos_tipos_validos["ausencias"]
        
        dataset_integrado = integrar_datasets(empleados_limpio, evaluaciones_limpio, capacitaciones_limpio, ausencias_limpio)
        dataset_con_features = crear_features(dataset_integrado)
        dataset_normalizado = normalizar_estandarizar(dataset_con_features)
        dataset_codificado, mapeo_codificacion = codificar_variables_categoricas(dataset_normalizado)
        resumen_p3 = generar_resumen_transform(dataset_integrado, dataset_con_features, dataset_codificado)
        
        save_json(project_path / "data" / "08_reporting" / "resumen_transformacion.json", resumen_p3)
        
        # Save processed data
        primary_dir = project_path / "data" / "03_primary"
        primary_dir.mkdir(parents=True, exist_ok=True)
        dataset_codificado.to_csv(primary_dir / "dataset_final.csv", index=False)
        print(f"[SAVED] {primary_dir / 'dataset_final.csv'}")
        print("[OK] Pipeline 3 completed\n")
        
        # ==================== PIPELINE 4: DATA VALIDATION ====================
        print_section("PIPELINE 4: DATA VALIDATION")
        
        from evaluacion_1.pipelines.pipeline_4_data_validation.nodes import (
            validar_integridad_datos,
            comparar_raw_vs_final,
            calcular_score_calidad,
            generar_resumen_ejecutivo,
        )
        
        validaciones = validar_integridad_datos(dataset_codificado)
        comparacion = comparar_raw_vs_final(datos_cargados, dataset_codificado)
        score_calidad = calcular_score_calidad(validaciones, comparacion)
        resumen_ejecutivo = generar_resumen_ejecutivo(validaciones, comparacion, score_calidad)
        
        save_json(project_path / "data" / "08_reporting" / "validacion_integridad.json", validaciones)
        save_json(project_path / "data" / "08_reporting" / "comparacion_raw_final.json", comparacion)
        save_json(project_path / "data" / "08_reporting" / "score_calidad.json", score_calidad)
        save_json(project_path / "data" / "08_reporting" / "resumen_ejecutivo.json", resumen_ejecutivo)
        
        print("[OK] Pipeline 4 completed\n")
        
        # ==================== FINAL SUMMARY ====================
        print_section("RESUMEN FINAL")
        print("[OK] TODOS LOS PIPELINES EJECUTADOS EXITOSAMENTE\n")
        
        print("[INFO] Archivos generados:\n")
        
        reporting_path = project_path / "data" / "08_reporting"
        if reporting_path.exists():
            print("  Reportes JSON:")
            for file in sorted(reporting_path.glob("*.json")):
                size_kb = file.stat().st_size / 1024
                print(f"    - {file.name} ({size_kb:.1f} KB)")
        
        primary_path = project_path / "data" / "03_primary"
        if primary_path.exists():
            print("\n  Datos procesados:")
            for file in sorted(primary_path.glob("*.csv")):
                size_kb = file.stat().st_size / 1024
                print(f"    - {file.name} ({size_kb:.1f} KB)")
        
        print("\n" + "="*70)
        print("[SUCCESS] Proyecto completado exitosamente!".center(70))
        print("="*70 + "\n")
        
        return True
        
    except Exception as e:
        print(f"\n[ERROR] {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
