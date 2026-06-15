# Uma empresa fez uma pesquisa de satisfação onde as notas possíveis eram apenas 1
# (Ruim), 2 (Bom) e 3 (Excelente). Crie uma lista longa simulando as respostas de 20
# clientes (ex: votos = [1, 2, 3, 2, 2, 1, 3, ...]).
# Cálculos exigidos: Crie uma lógica para contar quantas vezes cada nota aparece na
# lista. Em seguida, calcule o percentual que cada categoria representa em relação ao total
# de 20 votos.
# Saída: Imprima um relatório gerencial informando a quantidade absoluta de votos e a
# porcentagem para "Ruim", "Bom" e "Excelente". Indique também qual foi a avaliação
# vencedora (a que teve mais votos).

votos = []
qntd_ruim = 0
qntd_bom = 0
qntd_excelente = 0

for i in range(20):
    voto = int(input("Digite a nota do cliente (1 - Ruim, 2 - Bom, 3 - Excelente): "))
    while voto < 1 or voto > 3:
        print("Nota inválida. Digite novamente.")
        voto = int(input("Digite a nota do cliente (1 - Ruim, 2 - Bom, 3 - Excelente): "))
    votos.append(voto)

for i in votos:
    if i == 1:
        qntd_ruim = qntd_ruim + 1
    elif i == 2:
        qntd_bom = qntd_bom + 1
    elif i == 3:
        qntd_excelente = qntd_excelente + 1

percentual_ruim = (qntd_ruim / 20) * 100
percentual_bom = (qntd_bom / 20) * 100
percentual_excelente = (qntd_excelente / 20) * 100

print(f"Quantidade de votos Ruim: {qntd_ruim} ({percentual_ruim:.2f}%)")
print(f"Quantidade de votos Bom: {qntd_bom} ({percentual_bom:.2f}%)")
print(f"Quantidade de votos Excelente: {qntd_excelente} ({percentual_excelente:.2f}%)")

if qntd_ruim > qntd_bom and qntd_ruim > qntd_excelente:
    print("A avaliação vencedora foi: Ruim")

elif qntd_bom > qntd_ruim and qntd_bom > qntd_excelente:
    print("A avaliação vencedora foi: Bom")

elif qntd_excelente > qntd_ruim and qntd_excelente > qntd_bom:
    print("A avaliação vencedora foi: Excelente")

elif qntd_ruim == qntd_bom and qntd_ruim > qntd_excelente:
    print("Houve um empate entre as avaliações Ruim e Bom.")

elif qntd_ruim == qntd_excelente and qntd_ruim > qntd_bom:
    print("Houve um empate entre as avaliações Ruim e Excelente.")

elif qntd_bom == qntd_excelente and qntd_bom > qntd_ruim:
    print("Houve um empate entre as avaliações Bom e Excelente.")
    
else:
    print("Houve um empate entre as avaliações.")

