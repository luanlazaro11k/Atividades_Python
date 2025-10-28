#Faça um programa que leia o comprimento de cateto oposto e do cateto adjacente de um triangulo retangulo , calcule e mostre o cumprimento da hipotenusa
cateto_oposto = float(input("Digite o valor do cateto oposto: "))
cateto_adjacente = float(input("Digite o valor do cateto adjacente: "))
hipotenusa = (cateto_adjacente ** 2 + cateto_oposto ** 2) **(1/2)
print(f"O comprimento da hipotenusa é de {hipotenusa:.2f}")