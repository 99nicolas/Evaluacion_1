"""
Script para ejecutar Pipeline 1: Data Ingestion
Carga los 4 CSV, explora, detecta problemas y genera reporte
"""
import os
os.chdir(r"C:\Users\W608-PCXX\Desktop\Evaluacion_1")

from kedro.framework.session import KedroSession
from kedro.framework.context import KedroContext

# Crear sesión Kedro
session = KedroSession.create()
context = session.load_context()

# Ejecutar Pipeline 1
print("="*70)
print("🚀 EJECUTANDO PIPELINE 1: DATA INGESTION")
print("="*70)

session.run(pipeline_name="pipeline_1_data_ingestion")

print("\n" + "="*70)
print("✅ PIPELINE 1 COMPLETADO")
print("="*70)
print("\n📊 Archivos generados:")
print("   • data/04_feature/datos_raw_cargados.pkl")
print("   • data/08_reporting/exploracion_datos_raw.json")
print("   • data/08_reporting/problemas_calidad_detectados.json")
print("   • data/08_reporting/diagnostico_inicial.json")
