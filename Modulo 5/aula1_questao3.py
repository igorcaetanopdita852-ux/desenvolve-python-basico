import random
numero = random.randint(1,10)

while True:
    chute = int(input('Adivinhe o numero entre 1 e 10: '))

    if chute > numero:
        print('Muito alto, tente novamente!')
    elif chute < numero:
        print('Muito baixo, tente novamente!')
    else:
        print(f'Correto! O número é {numero}')
        break