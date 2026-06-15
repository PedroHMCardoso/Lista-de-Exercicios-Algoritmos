# Faça uma função que recebe um valor inteiro e verifica se o valor é
# par ou ímpar. A função deve retornar um valor inteiro. 

def par_impar(n):
    if n % 2 == 0:
        return 0
    else:
        return 1

num = int(input("Digite um número inteiro: "))
numero = par_impar(num)
if numero == 0:
    print(f"O número {num} é par.")
else:
    print(f"O número {num} é ímpar.")