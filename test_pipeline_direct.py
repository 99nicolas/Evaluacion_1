"""
Script directo: Ejecuta Pipeline 1 sin necesidad de KedroSession
"""
import sys
import os
import json
from pathlib import Path

# Set up path
project_path = Path(r"C:\Users\W608-PCXX\Desktop\Evaluacion_1")
os.chdir(project_path)
sys.path.insert(0, str(project_path / "src"))

print(f"[INFO] Working directory: {os.getcwd()}")

try:
    # Import pandas
    import pandas as pd
    print("[OK] Pandas imported")
    
    # Load raw data
    data_path = project_path / "data" / "01_raw"
    
    print("\n[LOADING] Reading CSV files...")
    evaluaciones_raw = pd.read_csv(data_path / "evaluaciones.csv")
    empleados_raw = pd.read_csv(data_path / "empleados.csv")
    capacitaciones_raw = pd.read_csv(data_path / "capacitaciones.csv")
    ausencias_raw = pd.read_csv(data_path / "ausencias.csv")
    
    print(f"  - evaluaciones: {evaluaciones_raw.shape}")
    print(f"  - empleados: {empleados_raw.shape}")
    print(f"  - capacitaciones: {capacitaciones_raw.shape}")
    print(f"  - ausencias: {ausencias_raw.shape}")
    
    # Import node functions from Pipeline 1
    from evaluacion_1.pipelines.pipeline_1_data_ingestion.nodes import (
        cargar_datos_raw,
        exploracion_inicial,
        deteccion_problemas_calidad,
        generar_reporte_diagnostico,
    )
    print("\n[OK] Pipeline 1 nodes imported successfully")
    
    # Execute nodes
    print("\n" + "="*70)
    print("[EXEC] PIPELINE 1: DATA INGESTION")
    print("="*70)
    
    # Node 1: Load data
    print("\n[NODE 1] cargar_datos_raw...")
    datos_cargados = cargar_datos_raw(evaluaciones_raw, empleados_raw, capacitaciones_raw, ausencias_raw)
    print(f"  -> Result: {type(datos_cargados)}")
    
    # Node 2: Initial exploration
    print("\n[NODE 2] exploracion_inicial...")
    exploracion = exploracion_inicial(datos_cargados)
    print(f"  -> Result: Keys: {list(exploracion.keys())}")
    
    # Node 3: Quality problems
    print("\n[NODE 3] deteccion_problemas_calidad...")
    problemas = deteccion_problemas_calidad(datos_cargados, exploracion)
    print(f"  -> Result: Keys: {list(problemas.keys())}")
    
    # Node 4: Generate report
    print("\n[NODE 4] generar_reporte_diagnostico...")
    reporte = generar_reporte_diagnostico(datos_cargados, problemas)
    print(f"  -> Result: {type(reporte)}")
    
    # Save report
    reporting_dir = project_path / "data" / "08_reporting"
    reporting_dir.mkdir(parents=True, exist_ok=True)
    
    report_path = reporting_dir / "diagnostico_inicial.json"
    with open(report_path, 'w') as f:
        json.dump(reporte, f, indent=2, default=str)
    
    print(f"\n[OK] Report saved to: {report_path}")
    print("\n[SUCCESS] PIPELINE 1 COMPLETED!")
    
except Exception as e:
    print(f"\n[ERROR] {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
