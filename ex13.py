numeros = [12, 45, 7, 23, 56, 34]

maior = max(numeros)
segundo_maior = float('-inf')

for n in numeros:
    if n > segundo_maior and n < maior:
        segundo_maior = n

print("O segundo maior número é:", segundo_maior)
