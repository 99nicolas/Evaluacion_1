"""
Pipeline 1: Data Ingestion
Define la estructura del pipeline
"""
from kedro.pipeline import Pipeline, node
from .nodes import (
    cargar_datos_raw,
    exploracion_inicial,
    deteccion_problemas_calidad,
    generar_reporte_diagnostico,
)


def create_pipeline(**kwargs) -> Pipeline:
    """
    Create the Data Ingestion pipeline
    
    Returns:
        A Pipeline object
    """
    return Pipeline(
        [
            node(
                func=cargar_datos_raw,
                inputs=[
                    "evaluaciones_raw",
                    "empleados_raw",
                    "capacitaciones_raw",
                    "ausencias_raw",
                ],
                outputs="datos_raw_cargados",
                name="cargar_datos_raw_node",
            ),
            node(
                func=exploracion_inicial,
                inputs="datos_raw_cargados",
                outputs="exploracion_datos_raw",
                name="exploracion_inicial_node",
            ),
            node(
                func=deteccion_problemas_calidad,
                inputs=["datos_raw_cargados", "exploracion_datos_raw"],
                outputs="problemas_calidad_detectados",
                name="deteccion_problemas_node",
            ),
            node(
                func=generar_reporte_diagnostico,
                inputs=["exploracion_datos_raw", "problemas_calidad_detectados"],
                outputs="reporte_diagnostico",
                name="generar_reporte_node",
            ),
        ]
    )
