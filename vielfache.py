def multiple(n):
    multiple = []
    current = 0
    for i in range(0,n):
        if i % 3 == 0 or i % 5 == 0:
            multiple.append(i)

    return sum(multiple)
print(multiple(6))

