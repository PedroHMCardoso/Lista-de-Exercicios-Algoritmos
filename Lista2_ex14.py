# Faça um algoritmo que receba três notas, calcule e mostre a média e o conceito
# que segue a tabela abaixo:
# 8,0 |⎯| 10,0 A
# 7,0 |⎯ 8,0 B
# 6,0 |⎯ 7,0 C
# 5,0 |⎯ 6,0 D
# 0,0 |⎯ 5,0 E

n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))
media = (n1 + n2 + n3) / 3
if media >= 8.0 and media <= 10.0:
    print(f"A média é {media} e o conceito é A")

elif media >= 7.0 and media < 8.0:
    print(f"A média é {media} e o conceito é B")

elif media >= 6.0 and media < 7.0:
    print(f"A média é {media} e o conceito é C")

elif media >= 5.0 and media < 6.0:
    print(f"A média é {media} e o conceito é D")

elif media >= 0.0 and media < 5.0:
    print(f"A média é {media} e o conceito é E")
    