# Crie um programa que exiba um menu interativo para o usuário com
# opções de conversão de medidas.
# O programa deve rodar continuamente até que o usuário escolha a
# opção de sair.
# O menu deve ter 3 opções: Converter Celsius para Fahrenheit,
# Converter Metros para Centímetros e Sair.
# Crie uma função específica para cada cálculo de conversão.
# Se o usuário digitar uma opção que não existe, o programa deve
# avisar que a opção é inválida e mostrar o menu novamente.

escolha = str()

while escolha != "celsius para F" and "m para cm" and "sair":
    escolha = str(input("Escolha entre essas opções:\ncelsius para F\nm para cm\nsair\n")).lower()

    def c_para_f(graus):
        f = float((1.8 * graus) + 32)
        return f
    
    def m_para_cm(metro):
        centimetro = float(100 * metro)
        return centimetro
    
    if escolha == "celsius para f":
        temperatura = float(input("Qual temperatura você quer conveter para F?\n"))
        temp:float = c_para_f(temperatura)
        print(f"{temp}°F")

    elif escolha == "m para cm":
        medida = float(input("Quantos metros você quer converter para cm?\n"))
        cm = m_para_cm(medida)
        print(f"{cm}")
    
    else:
        break