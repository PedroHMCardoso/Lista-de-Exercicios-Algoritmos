# Desenvolva um programa que simule as operações básicas de um
# caixa eletrônico. O cliente começa com um saldo de R$ 0,00. O
# programa deve exibir um menu contínuo com as seguintes regras:
# • O menu deve ter 4 opções: Ver Saldo, Depositar, Sacar e Sair.
# • Crie uma função para o depósito e outra para o saque. Ambas
# devem receber o saldo atual e o valor da operação. Obs:
# devem retornar o saldo atualizado.
# • A função de saque não pode permitir que o usuário saque um
# valor maior do que ele tem na conta (deve exibir uma
# mensagem de erro).
# • Valores de depósito e saque não podem ser negativos

saldo = float(0)
escolha = int(0)

def dep(add):
    global saldo
    saldo = saldo + add
    return saldo

def sac(rem):
    global saldo
    if rem < saldo:
        saldo = saldo - rem
        return saldo
    else:
        print("saldo insuficiente")
        return saldo

while escolha != 4:
    escolha = int(input("Escolha entre essas opções:\nVer Saldo -> 1\nDepositar -> 2\nSacar -> 3\nSair -> 4\n"))
    match escolha:
        
        case 1:
            print(f"Seu saldo é de: {saldo}")

        case 2:
            d = float(input("Valor a ser depositado: "))
            while d < 0:
                d = float(input("Valor a ser depositado: "))
                if d > 0:
                    break
            deposito = dep(d)
            print(f"Seu saldo é de: {saldo}")

        case 3:
            s = float(input("Valor a ser sacado: "))
            while s < 0:
                s = float(input("Valor a ser sacado: "))
                if s > 0:
                    break
            saque = sac(s)
            print(f"Seu saldo é de: {saldo}")

        case 4:
            break