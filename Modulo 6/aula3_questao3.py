import random

lista = [random.randint(-10, 10) for i in range(20)]

print("Original:", lista)

inicio = 0
fim = 0
maior = 0

i = 0

while i < len(lista):
    if lista[i] < 0:
        j = i

        while j < len(lista) and lista[j] < 0:
            j += 1

        quantidade = j - i

        if quantidade > maior:
            maior = quantidade
            inicio = i
            fim = j

        i = j
    else:
        i += 1

del lista[inicio:fim]

print("Editada:", lista)
