# Suponha que serão digitados 100 números inteiros via teclado, faça
# um algoritmo para:
# a. Somar os números positivos
# b. Contar os números negativos.
# c. A média dos números negativos e a média dos números
# positivos.
# d. A diferença entre o total de números positivos e negativos.

soma_positivos = 0
cont_positivos = 0
soma_negativos = 0
cont_negativos = 0



for i in range(100):
    num = int(input("Digite um número inteiro: "))

    if num > 0:
        soma_positivos = soma_positivos + num
        cont_positivos = cont_positivos + 1

    elif num < 0:
        cont_negativos = cont_negativos + 1
        soma_negativos = soma_negativos + num

if cont_positivos == 0:
    print("Não há números positivos para calcular a média.")
else:
    media_positivos = soma_positivos / cont_positivos

if cont_negativos == 0:
    print("Não há números negativos para calcular a média.")
else:
    media_negativos = soma_negativos / cont_negativos

diferenca = cont_positivos - cont_negativos

if diferenca < 0:
    diferenca = diferenca * -1

print(f"A soma dos números positivos é: {soma_positivos}")
print(f"A quantidade de números negativos é: {cont_negativos}")
print(f"A média dos números positivos é: {media_positivos}")
print(f"A média dos números negativos é: {media_negativos}")
print(f"A diferença entre os números positivos e negativos é: {diferenca}")