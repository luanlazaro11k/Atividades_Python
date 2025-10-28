#Faça um programa que leia a laragura e a altura de uma parede em metros,calcule a sua área e a quantidade de tinta nescessaria para pinta-la sabendo que cada litro de tinta pinta uma area de 2m**2
largura = float(input("Digite a largura em metros: "))
altura = float(input("Digite a altura em metros: "))
area = largura * altura
quantidade_de_tinta_litros = area/2
print(f"A quantidade nescessaria é de {quantidade_de_tinta_litros:.2} de litros de tinta")
