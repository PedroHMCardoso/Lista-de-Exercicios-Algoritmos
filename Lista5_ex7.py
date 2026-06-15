# Faça um algoritmo para ler um número até que o usuário opte por
# terminar a entrada dos dados e, mostre na tela as seguintes
# informações: a média dos números, o maior e o menor número.

media = 0 
menor = None
maior = None
cont = 0
soma = 0
op = 0
while op != 1:
    op = int(input("Digite 1 para terminar a entrada dos dados ou 0 para continuar: "))
    if op != 1:
        cont = cont + 1
        n = int(input("Digite um número: "))
        soma = soma + n

        if menor is None and maior is None:
            menor = n
            maior = n

        else:
            if n > maior:
                maior = n
            if n < menor:
                menor = n
        
    else:
        break
media = soma / cont
print(f"O maior número é: {maior}")
print(f"O menor número é: {menor}")
print(f"A média dos números é: {media}") 