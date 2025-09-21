"""
Radix Sort implementation.

Only works with integers.
"""

def is_all_int(items, key=lambda x: x):
    """Check if all values extracted by key function are integers."""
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


def radix_sort(items, key=lambda x: x, reverse=False, **kwargs):
    """
    Sort items using radix sort algorithm.
    Only works with integers.
    
    Args:
        items: List of items to sort
        key: Function to extract comparison key from each item
        reverse: If True, sort in descending order
        **kwargs: Additional arguments (ignored)
        
    Returns:
        New sorted list
        
    Raises:
        ValueError: If items contain non-integer values
    """
    if not items:
        return []
    
    # Validate that all values are integers
    if not is_all_int(items, key):
        raise ValueError("Radix sort only works with integers")
    
    # Create a copy to avoid modifying the original
    result = items.copy()
    
    # Handle negative numbers by separating them
    negative_items = []
    non_negative_items = []
    
    for item in result:
        if key(item) < 0:
            negative_items.append(item)
        else:
            non_negative_items.append(item)
    
    def counting_sort_for_radix(arr, exp):
        """Counting sort for radix sort."""
        n = len(arr)
        output = [0] * n
        count = [0] * 10
        
        # Count occurrences of each digit
        for item in arr:
            digit = (abs(key(item)) // exp) % 10
            count[digit] += 1
        
        # Change count[i] so it contains actual position
        for i in range(1, 10):
            count[i] += count[i - 1]
        
        # Build output array
        for i in range(n - 1, -1, -1):
            digit = (abs(key(arr[i])) // exp) % 10
            output[count[digit] - 1] = arr[i]
            count[digit] -= 1
        
        # Copy output array to arr
        for i in range(n):
            arr[i] = output[i]
    
    def radix_sort_positive(arr):
        """Radix sort for non-negative numbers."""
        if not arr:
            return arr
        
        # Find maximum number to know number of digits
        max_val = max(abs(key(item)) for item in arr)
        
        # Do counting sort for every digit
        exp = 1
        while max_val // exp > 0:
            counting_sort_for_radix(arr, exp)
            exp *= 10
        
        return arr
    
    # Sort positive and negative numbers separately
    sorted_non_negative = radix_sort_positive(non_negative_items)
    
    # For negative numbers, sort by absolute value then reverse
    if negative_items:
        sorted_negative = radix_sort_positive(negative_items)
        sorted_negative.reverse()  # Reverse because more negative should come first
    else:
        sorted_negative = []
    
    # Combine results
    if not reverse:
        # Ascending: negatives first, then non-negatives
        final_result = sorted_negative + sorted_non_negative
    else:
        # Descending: non-negatives reversed first, then negatives reversed
        final_result = sorted_non_negative[::-1] + sorted_negative[::-1]
    
    return final_result
