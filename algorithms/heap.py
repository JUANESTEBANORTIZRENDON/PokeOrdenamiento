"""
Heap Sort implementation.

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


def heap_sort(items, key=lambda x: x, reverse=False, **kwargs):
    """
    Sort items using heap sort algorithm.
    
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
    
    def heapify(arr, n, i):
        """Heapify a subtree rooted with node i."""
        largest = i  # Initialize largest as root
        left = 2 * i + 1  # Left child
        right = 2 * i + 2  # Right child
        
        # Check if left child exists and is greater than root
        if left < n:
            left_key = to_comparable(key(arr[left]))
            largest_key = to_comparable(key(arr[largest]))
            
            if not reverse:
                should_update = left_key > largest_key
            else:
                should_update = left_key < largest_key
            
            if should_update:
                largest = left
        
        # Check if right child exists and is greater than largest so far
        if right < n:
            right_key = to_comparable(key(arr[right]))
            largest_key = to_comparable(key(arr[largest]))
            
            if not reverse:
                should_update = right_key > largest_key
            else:
                should_update = right_key < largest_key
            
            if should_update:
                largest = right
        
        # Change root if needed
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            # Heapify the root
            heapify(arr, n, largest)
    
    # Build a maxheap (or minheap if reverse)
    for i in range(n // 2 - 1, -1, -1):
        heapify(result, n, i)
    
    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        # Move current root to end
        result[0], result[i] = result[i], result[0]
        
        # Call heapify on the reduced heap
        heapify(result, i, 0)
    
    return result
