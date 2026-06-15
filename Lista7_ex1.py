# Crie duas listas vazias: nomes e medias. Escreva um programa que peça ao usuário
# para digitar o nome de 5 alunos e a média final de cada um. Guarde os nomes na
# primeira lista e as médias na segunda lista.
# Cálculos exigidos: Após o cadastro, o programa deve percorrer as listas e calcular a
# média geral da turma.
# Saída: Imprima o nome de cada aluno ao lado de sua nota e, ao final, informe quantos
# alunos ficaram acima da média geral da turma (6.0)

acima_media = 0
soma = 0
nomes = []
medias = []

for i in range(5):
    nome = input("Digite o nome do aluno: ")
    media = float(input("Digite a média final do aluno: "))
    nomes.append(nome)
    medias.append(media)

for i in range(len(medias)):
    soma = medias[i] + soma

media_geral = soma / len(medias)

for i in range(len(nomes)):
    print(f"{nomes[i]}: {medias[i]}")

print(f"Média geral da turma: {media_geral}")

for i in range(len(medias)):
    if medias[i] > media_geral:
        acima_media = acima_media + 1

print(f"Quantidade de alunos acima da média geral: {acima_media}")
