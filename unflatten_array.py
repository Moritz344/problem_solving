def unflatten(flat_array) -> list:
    new_array = []
    i = 0
    while i < len(flat_array):
        x = flat_array[i]

        if x < 3:
            new_array.append(x)
            i += 1
        else:
            sub_array = flat_array[i:i + x]
            new_array.append(sub_array)
            i += x
    return new_array
       
print(unflatten([3,5,2,1]))
