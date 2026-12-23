lista_final = []
lista1 = []
lista2 = []

q_lista1 = int(input('Digite o numero de elementos da lista 1: '))
print(f'Digite os {q_lista1} elementos da lista 1:')

for i in range(q_lista1):
    n1 = int(input())
    lista1.append(n1)

q_lista2 = int(input('Digite o numero de elementos da lista 2: '))
print(f'Digite os {q_lista2} elementos da lista 2:')

for i in range(q_lista2):
    n2 = int(input())
    lista2.append(n2)

for i in range(max(q_lista1, q_lista2)):
    if i < n1:
        lista_final.append(lista1[i])
    if i < n2:
        lista_final.append(lista2[i])

print("Lista intercalada:", *lista_final)