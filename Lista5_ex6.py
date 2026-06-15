# Faça uma função que recebe por parâmetro o tempo de duração de
# uma fábrica expressa em segundos e imprima esse tempo em horas,
# minutos e segundos

def tempo(segundos):
    hr = segundos // 3600
    mn = (segundos % 3600) // 60
    seg = segundos % 60

    print(f"{hr} horas, {mn} minutos e {seg} segundos")

segundos = int(input("Digite o tempo de duração da fábrica em segundos: "))
tempo(segundos)