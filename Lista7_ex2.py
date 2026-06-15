# Um pequeno comércio quer analisar as movimentações do dia. Crie um programa
# que receba várias entradas financeiras e armazene-as em uma única lista chamada
# movimentações.
# Valores positivos representam vendas (receitas) e valores negativos representam
# pagamentos (despesas). Pare de registrar quando o usuário digitar 0.
# Cálculos exigidos: Percorra a lista para calcular o total arrecadado (soma dos
# positivos), o total gasto (soma dos negativos) e o saldo final do dia (receitas +
# despesas).
# Saída: Imprima um relatório financeiro simples mostrando esses três valores. Mostre
# também uma mensagem de "Lucro" se o saldo for positivo, ou "Prejuízo" se for
# negativo.

movimentacoes = []
total_arrecadado = 0
total_gasto = 0
saldo_final = 0

while True:
    valor = float(input("Digite uma movimentação financeira (0 para parar): "))
    if valor == 0:
        break
    movimentacoes.append(valor)

for valor in movimentacoes:
    if valor > 0:
        total_arrecadado = total_arrecadado + valor
    else:
        total_gasto = total_gasto + valor

saldo_final = total_arrecadado + total_gasto

print(f"Total arrecadado: {total_arrecadado}")
print(f"Total gasto: {total_gasto}")
print(f"Saldo final: {saldo_final}")

if saldo_final > 0:
    print("Lucro")
else:
    print("Prejuízo")