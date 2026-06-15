# Crie um programa onde o usuário vai digitando os preços dos produtos que está
# colocando no carrinho de supermercado. Armazene todos os preços em uma lista. O
# cadastro termina quando o usuário digitar um valor negativo.
# Cálculos exigidos: Calcule o valor total da compra. Se o cliente comprou mais de 10
# itens no total, ele ganha um desconto fixo de 5% sobre o valor bruto.
# Saída: Exiba a quantidade total de produtos comprados, o valor bruto, o valor do
# desconto calculado e o valor final a ser pago.

compras=[]
total = 0

while True:
    preco=float(input("Digite o preço do produto (ou um valor negativo para finalizar): "))
    if preco >= 0:
        compras.append(preco)
    else:
        break

qntd = len(compras)
for i in range(qntd):
    total = total + compras[i]

if qntd > 10:
    desconto = total * 0.05
else:
    desconto = 0

valor_final = total - desconto

print(f"Quantidade total de produtos comprados: {qntd}")
print(f"Valor bruto: R$ {total:.2f}")
print(f"Valor do desconto: R$ {desconto:.2f}")
print(f"Valor final a ser pago: R$ {valor_final:.2f}")