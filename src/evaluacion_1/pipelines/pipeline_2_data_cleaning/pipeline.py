"""
Pipeline 2: Data Cleaning
Define la estructura del pipeline de limpieza
"""
from kedro.pipeline import Pipeline, node
from .nodes import (
    cargar_datos_para_limpieza,
    limpiar_valores_nulos,
    eliminar_duplicados,
    validar_tipos_datos,
    generar_estadisticas_post_limpieza,
)


def create_pipeline(**kwargs) -> Pipeline:
    """
    Create the Data Cleaning pipeline
    
    Returns:
        A Pipeline object
    """
    return Pipeline(
        [
            node(
                func=cargar_datos_para_limpieza,
                inputs=["datos_raw_cargados", "problemas_calidad_detectados"],
                outputs=["datos_para_limpiar", "problemas_para_resolver"],
                name="cargar_datos_limpieza_node",
            ),
            node(
                func=limpiar_valores_nulos,
                inputs=["datos_para_limpiar", "problemas_para_resolver"],
                outputs="datos_sin_nulos",
                name="limpiar_nulos_node",
            ),
            node(
                func=eliminar_duplicados,
                inputs="datos_sin_nulos",
                outputs="datos_sin_duplicados",
                name="eliminar_duplicados_node",
            ),
            node(
                func=validar_tipos_datos,
                inputs="datos_sin_duplicados",
                outputs="datos_validados",
                name="validar_tipos_node",
            ),
            node(
                func=generar_estadisticas_post_limpieza,
                inputs="datos_validados",
                outputs="estadisticas_limpieza",
                name="estadisticas_limpieza_node",
            ),
        ]
    )
