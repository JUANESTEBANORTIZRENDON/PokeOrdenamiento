"""
Implementación de Ordenamiento por Mezcla.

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


def merge_sort(items, key=lambda x: x, reverse=False, **kwargs):
    """
    Ordena elementos usando el algoritmo de ordenamiento por mezcla.
    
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
    
    def merge(left, right):
        """Mezcla dos arreglos ordenados en un arreglo ordenado."""
        merged = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            left_key = to_comparable(key(left[i]))
            right_key = to_comparable(key(right[j]))
            
            if not reverse:
                should_take_left = left_key <= right_key
            else:
                should_take_left = left_key >= right_key
            
            if should_take_left:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        
        # Add remaining elements
        merged.extend(left[i:])
        merged.extend(right[j:])
        
        return merged
    
    def merge_sort_recursive(arr):
        """Ordena recursivamente el arreglo usando ordenamiento por mezcla."""
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = merge_sort_recursive(arr[:mid])
        right = merge_sort_recursive(arr[mid:])
        
        return merge(left, right)
    
    return merge_sort_recursive(result)
