# Faça um programa que carregue uma lista com oito números inteiros e mostre:
# a. Os números múltiplos de dois;
# b. Os números múltiplos de três;

n = [1, 2, 3, 4, 5, 6, 7, 8]
multiplos_dois = []
multiplos_tres = []

for i in n:
    if i % 2 == 0:
        multiplos_dois.append(i)
    if i % 3 == 0:
        multiplos_tres.append(i)

print(f"Números múltiplos de dois: {multiplos_dois}")
print(f"Números múltiplos de três: {multiplos_tres}")
