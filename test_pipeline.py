"""
Script simple para ejecutar Pipeline 1 y verificar
"""
import sys
import os
from pathlib import Path

# Set up path
project_path = Path(r"C:\Users\W608-PCXX\Desktop\Evaluacion_1")
os.chdir(project_path)
sys.path.insert(0, str(project_path / "src"))

print(f"[INFO] Working directory: {os.getcwd()}")
print(f"[INFO] Python path includes: {project_path / 'src'}")

try:
    from kedro.framework.session import KedroSession
    print("[OK] Kedro session import successful")
    
    session = KedroSession.create()
    print("[OK] Kedro session created")
    
    print("\n[EXEC] Running Pipeline 1: Data Ingestion...")
    result = session.run(pipeline_name="pipeline_1_data_ingestion")
    print(f"[OK] Pipeline executed. Result: {result}")
    
except Exception as e:
    print(f"[ERROR] {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
