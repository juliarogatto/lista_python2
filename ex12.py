nomes = ["Lucas", "Mariana", "João", "Beatriz", "Gabriel"]
busca = input("Digite um nome para procurar: ")

if busca in nomes:
    print(f"{busca} está na lista!")
else:
    print(f"{busca} não foi encontrado")
