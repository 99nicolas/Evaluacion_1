"""
Script Maestro: Ejecuta todos los pipelines (1, 2, 3, 4)
Flujo completo de análisis de datos
"""
import os
import sys
from pathlib import Path

# Configurar directorio de trabajo
project_path = Path(r"C:\Users\W608-PCXX\Desktop\Evaluacion_1")
os.chdir(project_path)
sys.path.insert(0, str(project_path / "src"))

from kedro.framework.session import KedroSession

def print_banner(title):
    """Imprime un banner visual"""
    print("\n" + "="*70)
    print(f"🚀 {title}".center(70))
    print("="*70 + "\n")

def main():
    """Ejecuta todos los pipelines"""
    
    print_banner("PROYECTO: ANÁLISIS DE DATOS DE EMPLEADOS")
    print("Ejecutando 4 pipelines secuencialmente...")
    print("\nEstructura:")
    print("  1️⃣  Pipeline 1: Data Ingestion → Carga y exploración")
    print("  2️⃣  Pipeline 2: Data Cleaning → Limpieza de problemas")
    print("  3️⃣  Pipeline 3: Data Transform → Integración y features")
    print("  4️⃣  Pipeline 4: Data Validation → Validación final")
    
    try:
        # Crear sesión Kedro
        session = KedroSession.create()
        
        # ==================== PIPELINE 1 ====================
        print_banner("PIPELINE 1: DATA INGESTION")
        print("📋 Ejecutando...")
        try:
            session.run(pipeline_name="pipeline_1_data_ingestion")
            print("✅ Pipeline 1 completado exitosamente")
        except Exception as e:
            print(f"❌ Error en Pipeline 1: {e}")
            return False
        
        # ==================== PIPELINE 2 ====================
        print_banner("PIPELINE 2: DATA CLEANING")
        print("📋 Ejecutando...")
        try:
            session.run(pipeline_name="pipeline_2_data_cleaning")
            print("✅ Pipeline 2 completado exitosamente")
        except Exception as e:
            print(f"❌ Error en Pipeline 2: {e}")
            return False
        
        # ==================== PIPELINE 3 ====================
        print_banner("PIPELINE 3: DATA TRANSFORM")
        print("📋 Ejecutando...")
        try:
            session.run(pipeline_name="pipeline_3_data_transform")
            print("✅ Pipeline 3 completado exitosamente")
        except Exception as e:
            print(f"❌ Error en Pipeline 3: {e}")
            return False
        
        # ==================== PIPELINE 4 ====================
        print_banner("PIPELINE 4: DATA VALIDATION")
        print("📋 Ejecutando...")
        try:
            session.run(pipeline_name="pipeline_4_data_validation")
            print("✅ Pipeline 4 completado exitosamente")
        except Exception as e:
            print(f"❌ Error en Pipeline 4: {e}")
            return False
        
        # ==================== RESUMEN FINAL ====================
        print_banner("RESUMEN FINAL")
        print("✅ TODOS LOS PIPELINES EJECUTADOS EXITOSAMENTE\n")
        
        print("📊 Archivos generados:\n")
        
        reporting_path = project_path / "data" / "08_reporting"
        if reporting_path.exists():
            print("  Reportes:")
            for file in sorted(reporting_path.glob("*.json")):
                size_kb = file.stat().st_size / 1024
                print(f"    • {file.name} ({size_kb:.1f} KB)")
        
        primary_path = project_path / "data" / "03_primary"
        if primary_path.exists():
            print("\n  Datos primarios:")
            for file in sorted(primary_path.glob("*")):
                if file.is_file():
                    size_kb = file.stat().st_size / 1024
                    print(f"    • {file.name} ({size_kb:.1f} KB)")
        
        print("\n" + "="*70)
        print("🎯 PRÓXIMOS PASOS:".center(70))
        print("="*70)
        print("""
  1. Abre los reportes JSON en VS Code:
     • diagnostico_inicial.json
     • reporte_calidad.json
     • resumen_ejecutivo.json
  
  2. Visualiza el análisis interactivo:
     • Abre: notebooks/01_pipeline_1_analisis.ipynb
     • Ejecuta: jupyter lab
  
  3. Próximas acciones:
     • Análisis exploratorio (EDA)
     • Modelamiento predictivo
     • Visualizaciones avanzadas
        """)
        
        print("="*70)
        print("¡Proyecto completado! 🎉".center(70))
        print("="*70)
        
        return True
        
    except Exception as e:
        print_banner("ERROR")
        print(f"Error al iniciar sesión Kedro: {e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
