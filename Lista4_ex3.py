# Faça uma função que receba um texto por parâmetro e escreva-o na tela (print), em
# seguida retorne “Ok”

def falar_texto(texto):
    print(texto)
    return "Ok"
t = str(input("Escreva algo: "))
status = falar_texto(t)
print(f"{status}")