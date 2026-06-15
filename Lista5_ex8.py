# Faça um algoritmo que leia o nome, salário e número de filhos de
# 100 pessoas, e calcule:
# a. O salário médio das pessoas que possuam 2 filhos
# b. O salário médio das que não possuem filhos
# c. Qual a média salarial maior, entre os que têm um e dois filhos
# d. O salário médio geral

salario_2_filhos = 0
salario_sem_filhos = 0
salario_1_filho = 0
salario_2_filhos_cont = 0
salario_sem_filhos_cont = 0
salario_1_filho_cont = 0

for i in range(100):
    nome = input("Digite o nome da pessoa: ")
    salario = float(input("Digite o salário da pessoa: "))
    num_filhos = int(input("Digite o número de filhos da pessoa: "))

    if num_filhos == 2:
        salario_2_filhos = salario_2_filhos + salario
        salario_2_filhos_cont = salario_2_filhos_cont + 1

    elif num_filhos == 0:
        salario_sem_filhos = salario_sem_filhos + salario
        salario_sem_filhos_cont = salario_sem_filhos_cont + 1

    elif num_filhos == 1:
        salario_1_filho = salario_1_filho + salario
        salario_1_filho_cont = salario_1_filho_cont + 1

if salario_2_filhos_cont == 0:
    print("Não há pessoas com 2 filhos para calcular a média salarial.")
else:
    media_2_filhos = salario_2_filhos / salario_2_filhos_cont

if salario_sem_filhos_cont == 0:
    print("Não há pessoas sem filhos para calcular a média salarial.")
else:
    media_sem_filhos = salario_sem_filhos / salario_sem_filhos_cont

if salario_1_filho_cont == 0:
    print("Não há pessoas com 1 filho para calcular a média salarial.")
else:
    media_1_filho = salario_1_filho / salario_1_filho_cont

media_geral = (salario_2_filhos + salario_sem_filhos + salario_1_filho) / 100

print(f"O salário médio das pessoas que possuem 2 filhos é: {media_2_filhos}")
print(f"O salário médio das pessoas que possuem 1 filho é: {media_1_filho}")

if media_1_filho > media_2_filhos:
    print("A média salarial maior é entre os que têm um filho.")
elif media_2_filhos > media_1_filho:
    print("A média salarial maior é entre os que têm dois filhos.")
else:
    print("As médias salariais são iguais.")

print(f"O salário médio das pessoas que não possuem filhos é: {media_sem_filhos}")
print(f"O salário médio geral é: {media_geral}")    