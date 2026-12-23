import random
nums = []
for i in range(20):
   nums.append(random.randint(-10, 10))
print(nums)

inicio_fatia_maior, tam_fatia_maior = 0, 0
inicio_fatia_atual, tam_fatia_atual = 0, 0

for i in range(len(nums)):
    if nums[i] < 0:
        tam_fatia_atual +=1
        if tam_fatia_atual ==1:
            inicio_fatia_atual = 1
    else:
        if tam_fatia_atual > tam_fatia_maior:
            tam_fatia_maior = tam_fatia_atual
            inicio_fatia_maior = inicio_fatia_atual
        tam_fatia_atual = 0
del nums[inicio_fatia_maior:inicio_fatia_maior+tam_fatia_maior]
print(nums)