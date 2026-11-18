def biggest_number(liste):
    max = liste[0]

    for i in range(1,len(liste)):
        print("zahl",liste[i],"zahl:",max)
        if liste[i] > max:
            max = liste[i]

    return max

print(biggest_number([1,2,5]))







