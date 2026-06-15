# Fazer um algoritmo para ajudar a bilheteria do metrô. O operador deve informar
# o tipo do bilhete (unitário, duplo ou 10 viagens) e o valor pago pelo passageiro.
# O sistema deve mostrar, então, a quantidade de bilhetes possíveis e o troco que o
# passageiro deve receber.
# Considere a seguinte tabela de preço:
# Bilhete unitário ..................................... 1,30
# Bilhete duplo ........................................ 2,60
# Bilhete de 10 viagens ......................... 12,00

bilhete = int(input("Escolha seu bilhete: \n1 -> Unitário \n2 -> Duplo \n3 -> 10 viagens: "))
troco =float(0)
qnt = int(0)
valor_pago = float(0)

if bilhete >= 1 and bilhete <= 3:
    valor_pago = float(input("Valor pago: "))
    match bilhete:
        case 1:
            qnt = int(valor_pago / 1.30)
            troco = valor_pago - (qnt * 1.30)
            print(f"Você comprou {qnt} bilhete e receberá {troco} de troco")

        case 2:
            qnt = int(valor_pago / 2.60)
            troco = valor_pago - (qnt * 2.60)
            print(f"Você comprou {qnt} bilhete e receberá {troco} de troco")
            
        case 3:
            qnt = int(valor_pago / 12.00)
            troco = valor_pago - (qnt * 12.00)
            print(f"Você comprou {qnt} bilhete e receberá {troco} de troco")

