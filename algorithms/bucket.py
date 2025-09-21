"""
Bucket Sort implementation.

"""

def is_all_numeric(items, key=lambda x: x):
    """Check if all values extracted by key function are numeric (int or float)."""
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

def to_comparable(value):
    """Convert a value to a comparable format for sorting."""
    if value is None:
        return ""
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, str):
        return value.lower()
    return str(value).lower()


def bucket_sort(items, key=lambda x: x, reverse=False, buckets_count=10, **kwargs):
    """
    Sort items using bucket sort algorithm.
    Only works with numeric values.
    
    Args:
        items: List of items to sort
        key: Function to extract comparison key from each item
        reverse: If True, sort in descending order
        buckets_count: Number of buckets to use (default=10)
        **kwargs: Additional arguments (ignored)
        
    Returns:
        New sorted list
        
    Raises:
        ValueError: If items contain non-numeric values
    """
    if not items:
        return []
    
    # Validate that all values are numeric
    if not is_all_numeric(items, key):
        raise ValueError("Bucket sort only works with numeric values")
    
    if buckets_count <= 0:
        raise ValueError("Number of buckets must be positive")
    
    # Extract all values for finding range
    values = [key(item) for item in items]
    
    if not values:
        return []
    
    # Find the range of input
    min_val = min(values)
    max_val = max(values)
    
    # Handle case where all values are the same
    if min_val == max_val:
        return items.copy()
    
    # Create buckets
    buckets = [[] for _ in range(buckets_count)]
    
    # Distribute items into buckets
    range_val = max_val - min_val
    
    for item in items:
        val = key(item)
        # Calculate bucket index
        if val == max_val:
            bucket_idx = buckets_count - 1
        else:
            bucket_idx = int((val - min_val) / range_val * buckets_count)
        
        buckets[bucket_idx].append(item)
    
    # Sort individual buckets using insertion sort
    def insertion_sort_bucket(bucket):
        """Simple insertion sort for bucket contents."""
        for i in range(1, len(bucket)):
            current_item = bucket[i]
            current_key = to_comparable(key(current_item))
            
            j = i - 1
            while j >= 0:
                compare_key = to_comparable(key(bucket[j]))
                
                if not reverse:
                    should_move = compare_key > current_key
                else:
                    should_move = compare_key < current_key
                
                if should_move:
                    bucket[j + 1] = bucket[j]
                    j -= 1
                else:
                    break
            
            bucket[j + 1] = current_item
        
        return bucket
    
    # Sort each bucket
    for bucket in buckets:
        insertion_sort_bucket(bucket)
    
    # Concatenate buckets
    result = []
    
    if not reverse:
        # Ascending order
        for bucket in buckets:
            result.extend(bucket)
    else:
        # Descending order - reverse bucket order and reverse each bucket
        for bucket in reversed(buckets):
            result.extend(reversed(bucket))
    
    return result
