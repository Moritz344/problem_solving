def smallest_number(arr):
    min = arr[0]

    for i in range(0,len(arr)):
        if arr[i] < min:
            min = arr[i]
    return min

print(smallest_number([-1,-4,23]))
