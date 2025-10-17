nomes = []
for i in range(5):
    nome = input(f"Digite o {i+1}º nome: ")
    nomes.append(nome)

ordem_inversa = sorted(nomes, reverse=True)

print("Lista original:", nomes)
print("Ordem alfabética inversa (Z–A):", ordem_inversa)
