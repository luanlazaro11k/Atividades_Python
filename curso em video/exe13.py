#Faça um algoritmo que leia o salário de um funcionario e mostre seu novo salário, com 15% de aumento
salario = float(input("Digite o valor do seu salário:  "))
novo_salario = salario * 0.15
novo_salario = novo_salario + salario
print(f"Seu novo salário é de R${novo_salario:.5}")
