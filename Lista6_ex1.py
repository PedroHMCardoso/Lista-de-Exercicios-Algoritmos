# aça um programa que carregue uma lista de seis elementos numéricos inteiros e
# mostre:
# a. A quantidade de números pares;
# b. Quais são os números pares;
# c. A quantidade de números ímpares;
# d. Quais são os números ímpares.
n = [1, 2, 3, 4, 5, 6]
pares = []
impares = []

for i in n:
    if i % 2 == 0:
        pares.append(i)
    else:
        impares.append(i)

print(f"Quantidade de números pares: {len(pares)}")
print(f"Números pares: {pares}")
print(f"Quantidade de números ímpares: {len(impares)}")
print(f"Números ímpares: {impares}")