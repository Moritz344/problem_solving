def positive_sum(arr):
    sum_positve_numbers = 0
    for i in range(0,len(arr)):
        if arr[i] > 0:
            sum_positve_numbers += arr[i]
    return sum_positve_numbers

print(positive_sum([1,-4,7,12]))
