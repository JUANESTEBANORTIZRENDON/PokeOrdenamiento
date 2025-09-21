"""
Implementación de Ordenamiento Rápido.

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


def quick_sort(items, key=lambda x: x, reverse=False, **kwargs):
    """
    Ordena elementos usando el algoritmo de ordenamiento rápido.
    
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
    
    def partition(arr, low, high):
        """Función de partición para ordenamiento rápido."""
        # Elegir el elemento más a la derecha como pivote
        pivot = arr[high]
        pivot_key = to_comparable(key(pivot))
        
        # Índice del elemento menor
        i = low - 1
        
        for j in range(low, high):
            current_key = to_comparable(key(arr[j]))
            
            if not reverse:
                should_swap = current_key <= pivot_key
            else:
                should_swap = current_key >= pivot_key
            
            if should_swap:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        
        # Place pivot in correct position
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1
    
    def quick_sort_recursive(arr, low, high):
        """Ordena recursivamente el arreglo usando ordenamiento rápido."""
        if low < high:
            # Partition the array
            pi = partition(arr, low, high)
            
            # Recursively sort elements before and after partition
            quick_sort_recursive(arr, low, pi - 1)
            quick_sort_recursive(arr, pi + 1, high)
    
    if len(result) > 1:
        quick_sort_recursive(result, 0, len(result) - 1)
    
    return result
