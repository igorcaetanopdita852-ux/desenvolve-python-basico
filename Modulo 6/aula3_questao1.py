q_lista1 = 0
lista1 = []
while q_lista1 < 4:
    q_lista1 = int(input('Digite o numero de elementos da lista 1: '))

print(f"Digite os {q_lista1} elementos da lista 1:")
for i in range(q_lista1):
    n1 = int(input())
    lista1.append(n1)

print(lista1[0:3])
print(lista1[-2::])
print(lista1[-1::-1])
print(lista1[::2])
print(lista1[0::2])
