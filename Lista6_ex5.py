# Dado as listas A e B de tamanho 6 e do tipo float faça um programa que,
# utilizando um laço de repetição, e, utilizando outro laço, inicialize os valores de ambas
# as listas, some os valores posição por posição e guarde o novo valor na lista A.

A = []
B = []

for i in range(6):
    num_a = float(input("Digite um número para a lista A: "))
    A.append(num_a)

for i in range(6):
    num_b = float(input("Digite um número para a lista B: "))
    B.append(num_b)

print(f"Lista A antes da soma: {A}")
print(f"Lista B: {B}")

for i in range(6):
    A[i] = A[i] + B[i]

print(f"Lista A após a soma: {A}")