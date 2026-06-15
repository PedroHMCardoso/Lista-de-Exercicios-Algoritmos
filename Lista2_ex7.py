# Escreva um algoritmo para ler um valor e escrever a mensagem “É PAR!” se o
# valor lido for par, ou escrever “É ÍMPAR!” caso contrário

n = int(input("Digite um número: "))

if n % 2 == 0:
    print("É PAR!")

else:
    print("É ÍMPAR!")