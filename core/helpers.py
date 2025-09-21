"""
Funciones auxiliares para Pokemon Sorter.
Proporciona funciones de utilidad para procesamiento y validación de datos.
"""

from typing import List, Dict, Union

def detect_fields(items: List[Dict]) -> List[str]:
    """
    Detecta todos los campos disponibles en una lista de diccionarios.
    
    Args:
        items: Lista de diccionarios a analizar
        
    Returns:
        Lista ordenada de nombres de campos únicos
    """
    if not items:
        return []
    
    # Get all unique keys from all items
    fields = set()
    for item in items:
        if isinstance(item, dict):
            fields.update(item.keys())
    
    return sorted(list(fields))


def to_comparable(value) -> Union[int, float, str]:
    """
    Convierte un valor a un formato comparable para ordenamiento.
    
    Args:
        value: Valor a convertir
        
    Returns:
        Valor comparable (int, float, o string en minúsculas)
    """
    if value is None:
        return ""
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, str):
        return value.lower()  # Case-insensitive string comparison
    return str(value).lower()


def is_all_int_nonneg(items: List[Dict], key=lambda x: x) -> bool:
    """
    Verifica si todos los valores extraídos por la función key son enteros no negativos.
    Requerido para el algoritmo counting sort.
    
    Args:
        items: Lista de elementos a verificar
        key: Función para extraer valor de cada elemento
        
    Returns:
        True si todos los valores son enteros no negativos, False en caso contrario
    """
    if not items:
        return False
    
    try:
        for item in items:
            value = key(item)
            if not isinstance(value, int) or value < 0:
                return False
        return True
    except (TypeError, KeyError, AttributeError):
        return False


def is_all_int(items: List[Dict], key=lambda x: x) -> bool:
    """
    Verifica si todos los valores extraídos por la función key son enteros.
    Requerido para el algoritmo radix sort.
    
    Args:
        items: Lista de elementos a verificar
        key: Función para extraer valor de cada elemento
        
    Returns:
        True si todos los valores son enteros, False en caso contrario
    """
    if not items:
        return False
    
    try:
        for item in items:
            value = key(item)
            if not isinstance(value, int):
                return False
        return True
    except (TypeError, KeyError, AttributeError):
        return False


def is_all_numeric(items: List[Dict], key=lambda x: x) -> bool:
    """
    Verifica si todos los valores extraídos por la función key son numéricos (int o float).
    Requerido para el algoritmo bucket sort.
    
    Args:
        items: Lista de elementos a verificar
        key: Función para extraer valor de cada elemento
        
    Returns:
        True si todos los valores son numéricos, False en caso contrario
    """
    if not items:
        return False
    
    try:
        for item in items:
            value = key(item)
            if not isinstance(value, (int, float)):
                return False
        return True
    except (TypeError, KeyError, AttributeError):
        return False
