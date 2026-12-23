import random
from collections import Counter
lista1 = []
lista2 = []

def contar_ocorrencias(lista, elementos):
    contagem = Counter(lista)
    return {elem: contagem.get(elem, 0) for elem in elementos}

for i in range(10):
    lista1.append(random.randint(0,50))
    lista2.append(random.randint(0,50))

interseccao = sorted(set(lista1) & set(lista2))

print('Lista1:',lista1)
print('Lista2:',lista2)
print('Intersecções:',interseccao)

contagem_lista1 = contar_ocorrencias(lista1, interseccao)
contagem_lista2 = contar_ocorrencias(lista2, interseccao)
print("Contagem de ocorrências:")
for elem in interseccao:
    print(f"{elem}: (lista1={contagem_lista1[elem]}, lista2={contagem_lista2[elem]})")