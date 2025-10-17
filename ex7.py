produtos = ["Arroz", "Feijão", "Macarrão", "Leite", "Açúcar"]
precos = [5.99, 7.49, 4.29, 3.99, 2.89]

for i in range(len(produtos)):
    print(f"Produto: {produtos[i]} - Preço: R${precos[i]:.2f}")
