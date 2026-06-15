# Faça uma função que receba 3 valores inteiros por parâmetro e
# imprima-os ordenados em ordem crescente
def ordem(a, b,c):
    if a < b and b < c:
        print(a, b, c)

    elif a < c and c < b:
        print(a, c, b)

    elif b < a and a < c:
        print(b, a, c)

    elif b < c and c < a:
        print(b, c, a)

    elif c < a and a < b:
        print(c, a, b)

    else:
        print(c, b, a) 

n1 = int(input("Digite o primeiro número inteiro: "))
n2 = int(input("Digite o segundo número inteiro: "))
n3 = int(input("Digite o terceiro número inteiro: "))
ordem(n1, n2, n3)
