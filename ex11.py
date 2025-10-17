numeros = []
for i in range(10):
    num = int(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

maiores_que_10 = [n for n in numeros if n > 10]

print("Lista completa:", numeros)
print("Números maiores que 10:", maiores_que_10)
