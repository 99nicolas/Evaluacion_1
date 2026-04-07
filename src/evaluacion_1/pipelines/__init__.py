"""Pipelines for Evaluacion_1 project"""
from .pipeline_1_data_ingestion.pipeline import create_pipeline as create_pipeline_1
from .pipeline_2_data_cleaning.pipeline import create_pipeline as create_pipeline_2
from .pipeline_3_data_transform.pipeline import create_pipeline as create_pipeline_3
from .pipeline_4_data_validation.pipeline import create_pipeline as create_pipeline_4

__all__ = [
    "create_pipeline_1",
    "create_pipeline_2",
    "create_pipeline_3",
    "create_pipeline_4"
]
