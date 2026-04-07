"""
Pipeline 3: Data Transform
Define la estructura del pipeline de transformación
"""
from kedro.pipeline import Pipeline, node
from .nodes import (
    integrar_datasets,
    crear_features,
    codificar_variables_categoricas,
    generar_resumen_transform,
)


def create_pipeline(**kwargs) -> Pipeline:
    """
    Create the Data Transform pipeline
    
    Returns:
        A Pipeline object
    """
    return Pipeline(
        [
            node(
                func=integrar_datasets,
                inputs=[
                    "empleados_limpio",
                    "evaluaciones_limpio",
                    "capacitaciones_limpio",
                    "ausencias_limpio",
                ],
                outputs="dataset_integrado",
                name="integrar_datasets_node",
            ),
            node(
                func=crear_features,
                inputs="dataset_integrado",
                outputs="dataset_con_features",
                name="crear_features_node",
            ),
            node(
                func=codificar_variables_categoricas,
                inputs="dataset_con_features",
                outputs=["dataset_codificado", "mapeo_codificacion"],
                name="codificar_variables_node",
            ),
            node(
                func=generar_resumen_transform,
                inputs=[
                    "dataset_integrado",
                    "dataset_con_features",
                    "dataset_codificado"
                ],
                outputs="resumen_transformacion",
                name="resumen_transform_node",
            ),
        ]
    )
