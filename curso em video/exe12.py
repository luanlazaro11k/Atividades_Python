#Faça um algoritmo que leia o preço de um produto e  mostre seu novo preço com 5% de desconto
preco = float(input("Digite o preço do produto em reais: "))
novo_preco = preco * 0.05
preco = preco - novo_preco
print(f"O novo preço do produto com o desconte de 5% é de R$ {preco:.4}")