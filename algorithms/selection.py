"""
Selection Sort implementation.

"""

def to_comparable(value):
    """Convert a value to a comparable format for sorting."""
    if value is None:
        return ""
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, str):
        return value.lower()
    return str(value).lower()


def selection_sort(items, key=lambda x: x, reverse=False, **kwargs):
    """
    Sort items using selection sort algorithm.
    
    Args:
        items: List of items to sort
        key: Function to extract comparison key from each item
        reverse: If True, sort in descending order
        **kwargs: Additional arguments (ignored)
        
    Returns:
        New sorted list
    """
    if not items:
        return []
    
    # Create a copy to avoid modifying the original
    result = items.copy()
    n = len(result)
    
    for i in range(n):
        # Find the minimum (or maximum if reverse) element in remaining array
        target_idx = i
        
        for j in range(i + 1, n):
            val_target = to_comparable(key(result[target_idx]))
            val_current = to_comparable(key(result[j]))
            
            # Choose based on reverse flag
            if not reverse:
                should_update = val_current < val_target
            else:
                should_update = val_current > val_target
            
            if should_update:
                target_idx = j
        
        # Swap the found element with the first element
        if target_idx != i:
            result[i], result[target_idx] = result[target_idx], result[i]
    
    return result
