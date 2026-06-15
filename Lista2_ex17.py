# Fazer um algoritmo, que considerando três valores informados pelo usuário,
# mostrar se eles correspondem ou não aos comprimentos dos lados de um
# Instituto Federal de Mato Grosso do Sul
# Lista de Exercícios
# triângulo. Em caso positivo, mostrar se é um triângulo eqüilátero, isósceles ou
# escaleno.
# Obs:
# - O comprimento de cada lado de um triângulo é menor do que a soma dos
# comprimentos dos outros dois lados.
# - Triângulo Eqüilátero: tem os comprimentos dos três lados iguais.
# - Triângulo Isósceles – tem os comprimentos de dois lados iguais.
# - Triângulo Escaleno – tem os comprimentos de seus três lados diferentes.

l1 = float(input("Digite o comprimeto do lado 1: "))
l2 = float(input("Digite o comprimeto do lado 2: "))
l3 = float(input("Digite o comprimeto do lado 3: "))

if l1 != 0 and l2 != 0 and l3 != 0:
    
    if l1 + l2 >= l3 and l1 + l3 >= l2 and l2 + l3 >= l1:
        print("É um triângulo")

        if l1 == l2 and l2 == l3:
            print("É um triângulo equilátero")

        elif l1 == l2 or l2 == l3 or l1 == l3:
            print("É um triângulo isósceles")

        else:
            print("É um triângulo escaleno")

    else:
        print("Não é um trianângulo")
        
else:
    print("Valores Inválidos")