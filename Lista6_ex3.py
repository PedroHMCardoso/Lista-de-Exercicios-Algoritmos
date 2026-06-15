# Uma escola deseja saber se existem alunos cursando, simultaneamente, as disciplinas
# Lógica e Linguagem de Programação. Coloque os números das matrículas dos alunos
# que cursam Lógica em uma lista, no máximo 10 alunos. Coloque os números das
# matrículas dos alunos que cursam Linguagem de Programação em outra lista, no
# máximo 8 alunos. Mostre o número de matrícula que aparece nas duas listas.

logica = []
linguagem = []

for i in range(10):
    comando = input("O aluno cursa Lógica? (s/n): ")

    if comando.lower() == "s":
        lc = int(input("Digite o número de matrícula do aluno: "))
        logica.append(lc)

    else:
        break

for i in range(8):
    comando = input("O aluno cursa Linguagem de Programação? (s/n): ")

    if comando.lower() == "s":
        lp = int(input("Digite o número de matrícula do aluno: "))
        linguagem.append(lp)

    else:
        break

comum = []
for i in logica:
    if i in linguagem:
        comum.append(i)

print(f"Matrículas dos alunos que cursam Lógica: {logica}")
print(f"Matrículas dos alunos que cursam Linguagem de Programação: {linguagem}")
print(f"Matrículas que aparecem em ambas as listas: {comum}")