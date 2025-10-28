#Faça um programa que leia um número de 0 a 9999 e mostre na tela cada um dos dígitos separados
numero = int(input("Digite um numero de 1 a 9999: "))
milhar = numero//1000
centena = (numero % 1000)//100
dezena = (numero % 100)//10
unidade = numero % 10
print(f" o numero é: {numero}\n"
      f" o milhar é: {milhar}\n"
      f" a centena : {centena}\n"
      f" a dezena é: {dezena}\n"
      f" a unidade é: {unidade}\n")

