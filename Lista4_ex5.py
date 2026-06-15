# Faça uma função que verifique se um valor é perfeito ou não. Um valor é dito perfeito
# quando ele é igual a soma dos seus divisores excetuando ele próprio. (Ex: 6 é perfeito,
# 6 = 1 + 2 + 3, que são seus divisores). A função deve retornar o valor inteiro 1 para
# verdadeiro e 0 caso contrário.

def verificar(num):
    soma_divisor = 0
    for i in range(1, num):
        if num % i == 0:
            soma_divisor = soma_divisor + i
    if soma_divisor == num:
        return 1
    else:
        return 0    

n1 = int(input("Digite o número a ser verificado: "))
numero = verificar(n1)
if verificar(n1) == 1:
    print(f"O número {n1} é perfeito!")
else:
    print(f"O número {n1} não é perfeito")