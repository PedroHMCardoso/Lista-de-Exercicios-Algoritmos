# Faça um algoritmo que leia 5 números e imprima quantos números maiores que
# 100 foram digitados.

n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
n3 = int(input("Digite o terceiro número: "))
n4 = int(input("Digite o quarto número: "))
n5 = int(input("Digite o quinto número: "))
contador = 0

if n1 > 100:
    contador = contador + 1

if n2 > 100:
    contador = contador + 1

if n3 > 100:
    contador = contador + 1

if n4 > 100:
    contador = contador + 1

if n5 > 100:
    contador = contador + 1
    
print(f"Quantidade de números maiores que 100: {contador}")