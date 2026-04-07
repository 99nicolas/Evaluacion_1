"""
Pipeline 4: Data Validation
Define la estructura del pipeline de validación
"""
from kedro.pipeline import Pipeline, node
from .nodes import (
    validar_integridad_datos,
    calcular_metricas_comparativas,
    generar_reporte_calidad,
    generar_resumen_ejecutivo,
)


def create_pipeline(**kwargs) -> Pipeline:
    """
    Create the Data Validation pipeline
    
    Returns:
        A Pipeline object
    """
    return Pipeline(
        [
            node(
                func=validar_integridad_datos,
                inputs="dataset_codificado",
                outputs="reporte_validacion",
                name="validar_integridad_node",
            ),
            node(
                func=calcular_metricas_comparativas,
                inputs=["datos_raw_cargados", "dataset_codificado"],
                outputs="metricas_comparativas",
                name="calcular_metricas_node",
            ),
            node(
                func=generar_reporte_calidad,
                inputs=["reporte_validacion", "metricas_comparativas"],
                outputs="reporte_calidad",
                name="generar_reporte_calidad_node",
            ),
            node(
                func=generar_resumen_ejecutivo,
                inputs=[
                    "reporte_validacion",
                    "metricas_comparativas",
                    "reporte_calidad"
                ],
                outputs="resumen_ejecutivo",
                name="resumen_ejecutivo_node",
            ),
        ]
    )
