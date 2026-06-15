# Faça uma função que recebe um valor inteiro e verifica se o valor é
# positivo ou negativo. A função deve retornar um valor inteiro. 

def verificar(n):
    if n >= 0:
        return 1
    else:
        return -1
    
num = int(input("Digite o número a ser analizado:"))
numero = verificar(num)

if numero == 1:
    print(f"O número {num} é positivo.")
else:
    print(f"O número {num} é negativo.")
