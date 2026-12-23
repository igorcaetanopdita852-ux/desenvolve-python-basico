import random
num_elementos = random.randint(5,20) #gera os a quantidades numeros
elementos = []
for i in range(num_elementos):
    numero = random.randint(1,10)  #gera um numro por vez e adiciona ele na lista e na soma
    elementos.append(numero)
print(elementos)
print(sum(elementos))   #os prints
print(sum(elementos)/num_elementos)