"""
Pipeline 2: Data Cleaning
Define la estructura del pipeline de limpieza con todos los pasos requeridos
"""
from kedro.pipeline import Pipeline, node
from .nodes import (
    cargar_datos_para_limpieza,
    limpiar_valores_nulos,
    estandarizar_fechas_y_strings,
    eliminar_duplicados,
    tratar_outliers,
    validar_tipos_datos,
    generar_estadisticas_post_limpieza,
)


def create_pipeline(**kwargs) -> Pipeline:
    """
    Create the Data Cleaning pipeline with all required transformations
    
    AD 1.2.1 - Tratamiento de valores nulos
    AD 1.2.2 - Estandarización de fechas y strings
    AD 1.2.3 - Eliminación de duplicados
    AD 1.2.4 - Tratamiento de outliers (Z-score e IQR)
    AD 1.2.5 - Validación de tipos de datos
    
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
                tags=["AD_1_2_1"],
            ),
            node(
                func=estandarizar_fechas_y_strings,
                inputs="datos_sin_nulos",
                outputs="datos_estandarizados",
                name="estandarizar_node",
                tags=["AD_1_2_2"],
            ),
            node(
                func=eliminar_duplicados,
                inputs="datos_estandarizados",
                outputs="datos_sin_duplicados",
                name="eliminar_duplicados_node",
                tags=["AD_1_2_3"],
            ),
            node(
                func=tratar_outliers,
                inputs="datos_sin_duplicados",
                outputs="datos_sin_outliers",
                name="tratar_outliers_node",
                tags=["AD_1_2_4"],
            ),
            node(
                func=validar_tipos_datos,
                inputs="datos_sin_outliers",
                outputs="datos_validados",
                name="validar_tipos_node",
                tags=["AD_1_2_5"],
            ),
            node(
                func=generar_estadisticas_post_limpieza,
                inputs="datos_validados",
                outputs="estadisticas_limpieza",
                name="estadisticas_limpieza_node",
            ),
        ]
    )
