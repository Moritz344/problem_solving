def count_positives_sum_negatives(arr) -> Array:
    """
    Given an array of integers.

    Return an array, where the first element is the count of positives numbers and the second element is sum of negative numbers. 0 is neither positive nor negative.
    
    If the input is an empty array or is null, return an empty array.
    
    Example
    For input [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15], you should return [10, -65].
    """
    if len(arr) == 0:
        return []

    count_of_positive_numbers = 0
    sum_of_negative_numbers = 0

    for i in range(0,len(arr)):
        if arr[i] > 0:
            count_of_positive_numbers += 1
        else:
            sum_of_negative_numbers += arr[i]
    return [count_of_positive_numbers,sum_of_negative_numbers]


print(count_positives_sum_negatives([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15]))
