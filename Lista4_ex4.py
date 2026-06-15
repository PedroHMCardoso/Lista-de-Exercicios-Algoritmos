# Faça um procedimento que recebe por parâmetro os valores necessários para o
# cálculo da fórmula de báskara e imprima as suas raízes, caso seja possível calcular.

import math
def calcular(a, b, c):
    delta = (b**2) - (4*a*c)
    if delta < 0:
        return None
    raiz_delta = math.sqrt(delta)
    x1 = (-b + raiz_delta) / (2 * a)
    x2 = (-b - raiz_delta) / (2 * a)

    return x1, x2
v1 = int(input("Digite o valor de a: "))
v2 = int(input("Digite o valor de b: "))
v3 = int(input("Digite o valor de c: "))
resultado = calcular(v1, v2, v3)
if resultado is None:
    print("Não existem raízes reais para delta")
else:
    x1, x2 = resultado
    print(f"Raízes: {x1} e {x2}")