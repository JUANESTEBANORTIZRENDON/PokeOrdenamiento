"""
Insertion Sort implementation.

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


def insertion_sort(items, key=lambda x: x, reverse=False, **kwargs):
    """
    Sort items using insertion sort algorithm.
    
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
    
    for i in range(1, len(result)):
        current_item = result[i]
        current_key = to_comparable(key(current_item))
        
        # Move elements that are greater (or less if reverse) than current_key
        # one position ahead of their current position
        j = i - 1
        
        while j >= 0:
            compare_key = to_comparable(key(result[j]))
            
            if not reverse:
                should_move = compare_key > current_key
            else:
                should_move = compare_key < current_key
            
            if should_move:
                result[j + 1] = result[j]
                j -= 1
            else:
                break
        
        # Place current_item at its correct position
        result[j + 1] = current_item
    
    return result
