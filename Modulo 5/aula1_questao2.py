import math
import random

soma = 0

quant_n = int(input('Digite quantos numeros serão gerados: '))

for i in range(quant_n):
    numero = random.randint(0, 100)
    soma += numero
    print(numero)
    

print(math.sqrt(soma))