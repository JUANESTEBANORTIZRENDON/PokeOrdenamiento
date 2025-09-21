"""
Implementación de Ordenamiento Burbuja.
"""

def to_comparable(value):
    """Convierte un valor a un formato comparable para ordenamiento."""
    if value is None:
        return ""
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, str):
        return value.lower()
    return str(value).lower()


def bubble_sort(items, key=lambda x: x, reverse=False, **kwargs):
    """
    Ordena elementos usando el algoritmo de ordenamiento burbuja.
    
    Args:
        items: Lista de elementos a ordenar
        key: Función para extraer clave de comparación de cada elemento
        reverse: Si es True, ordena en orden descendente
        **kwargs: Argumentos adicionales (ignorados)
        
    Returns:
        Nueva lista ordenada
    """
    if not items:
        return []
    
    # Crear una copia para evitar modificar la original
    result = items.copy()
    n = len(result)
    
    for i in range(n):
        # Bandera para optimizar - si no ocurren intercambios, la lista está ordenada
        swapped = False
        
        for j in range(0, n - i - 1):
            # Extraer valores para comparación
            val1 = to_comparable(key(result[j]))
            val2 = to_comparable(key(result[j + 1]))
            
            # Comparar basado en la bandera reverse
            should_swap = val1 > val2 if not reverse else val1 < val2
            
            if should_swap:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        
        # Si no ocurrió intercambio, el arreglo está ordenado
        if not swapped:
            break
    
    return result
