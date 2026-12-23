import random
lista = []
for i in range(20):
   lista.append(random.randint(-100, 100))
lista2 = sorted(lista)
print('Está é a lista ordenada:',lista2)
print('Assim que a lista foi gerada',lista)
print('Esse é o indice do maior numero ou item',lista.index(max(lista)))
print('Esse é o indice do menor numero ou item',lista.index(min(lista)))

#Decidi colocar esses textos para deixar a saida no terminal mais legivel e 
#compreensivel