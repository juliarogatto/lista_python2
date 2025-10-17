notas = []
for i in range(5):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota)

media = sum(notas) / len(notas)

acima_da_media = 0
for n in notas:
    if n > media:
        acima_da_media += 1

print("\nNotas digitadas:", notas)
print("Média das notas:", media)
print("Quantidade de notas acima da média:", acima_da_media)
