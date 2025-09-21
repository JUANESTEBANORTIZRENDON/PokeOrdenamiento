"""
Implementación de Ordenamiento por Conteo.

Donde k es el rango de valores de entrada.
Solo funciona con enteros no negativos.
"""

def is_all_int_nonneg(items, key=lambda x: x):
    """Verifica si todos los valores son enteros no negativos."""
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


def counting_sort(items, key=lambda x: x, reverse=False, **kwargs):
    """
    Ordena elementos usando el algoritmo de ordenamiento por conteo.
    Solo funciona with enteros no negativos.
    
    Args:
        items: Lista de elementos a ordenar
        key: Función para extraer clave de comparación de cada elemento
        reverse: Si es True, ordena en orden descendente
        **kwargs: Argumentos adicionales (ignorados)
        
    Returns:
        Nueva lista ordenada
        
    Raises:
        ValueError: Si los elementos contienen valores no enteros o negativos
    """
    if not items:
        return []
    
    # Validar que todos los valores sean enteros no negativos
    if not is_all_int_nonneg(items, key):
        raise ValueError("El ordenamiento por conteo solo funciona con enteros no negativos")
    
    # Extract all values for finding range
    values = [key(item) for item in items]
    
    if not values:
        return []
    
    # Encontrar el rango de valores
    max_val = max(values)
    min_val = min(values)
    
    # Crear arreglo de conteo
    range_size = max_val - min_val + 1
    count = [0] * range_size
    
    # Contar ocurrencias de cada valor
    for item in items:
        val = key(item)
        count[val - min_val] += 1
    
    # Construir el resultado ordenado
    result = []
    
    if not reverse:
        # Ascending order
        for i in range(range_size):
            actual_value = i + min_val
            # Find all items with this value
            for item in items:
                if key(item) == actual_value:
                    for _ in range(count[i]):
                        result.append(item)
                        count[i] -= 1
                        if count[i] == 0:
                            break
                    if count[i] == 0:
                        break
    else:
        # Descending order
        for i in range(range_size - 1, -1, -1):
            actual_value = i + min_val
            # Find all items with this value
            for item in items:
                if key(item) == actual_value:
                    for _ in range(count[i]):
                        result.append(item)
                        count[i] -= 1
                        if count[i] == 0:
                            break
                    if count[i] == 0:
                        break
    
    return result
