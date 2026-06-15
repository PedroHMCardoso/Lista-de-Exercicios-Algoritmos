# Faça um algoritmo que receba três notas de um aluno, calcule e mostre a média
# aritmética e a mensagem que segue a tabela abaixo. Para alunos de exame,
# calcule e mostre a nota mínima a ser tirada no exame para que o aluno obtenha
# aprovação, considerando que a média no exame é 6,0.
# Média Ponderada Conceito
# 0,0 |⎯ 3,0 Reprovado
# 3,0 |⎯ 7,0 Exame
# 7,0 |⎯| 10,0 Aprovado

n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))
media = (n1 + n2 + n3) / 3
if media < 3:
    print("Reprovado")
elif media < 7:
    print("Exame")
    nota_minima = 12 - media
    print(f"Nota mínima a ser tirada no exame: {nota_minima}")
else:
    print("Aprovado")