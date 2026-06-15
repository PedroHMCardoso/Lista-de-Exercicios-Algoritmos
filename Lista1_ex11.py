# Elabore um algoritmo para fazer a conversão de graus fahrenheit (º F) para
# graus celsius (º C). A fórmula para conversão é: c= 5/9 * (f-32)

temp = float(input("Digite a temperatura em graus Fahrenheit (º F): "))

celsius = 5 / 9 * (temp - 32)

print(f"A temperatura de {temp}º F é equivalente a {celsius}º C")