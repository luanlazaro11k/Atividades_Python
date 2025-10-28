#Crie um programa que leia o nome completo de uma pessoa e mostre: - O nome com todas as letras maiúsculas e minúsculas. - Quantas letras ao todo (sem considerar espaços). - Quantas letras tem o primeiro nome.
nome_completo =(input("Digite seu nome completo: "))
maiusculo = nome_completo.upper()
minusculo = nome_completo.lower()
tamanho_sem_espacos = len(nome_completo.replace(" ", ""))
qntd_primeiro_nome = len(nome_completo.split()[0])
print(f" O nome com todas as letras maisculas é : {maiusculo}\n"
      f" e em minusculas: {minusculo}\n"
      f" já quantas letras tem na frase sem cosiderar os espaços é: {tamanho_sem_espacos}\n"
      f" e a quantidade de letras no primeiro nome é de: {qntd_primeiro_nome}")
