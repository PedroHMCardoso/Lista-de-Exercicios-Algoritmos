# Encontre todos os números primos entre 2 e 20.000
for num in range(2, 2000+1):
    for i in range(2, num):
        if (num % i) == 0:
            break
        else:
            print(num)
