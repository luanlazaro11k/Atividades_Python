#Faça um programa que leia um ângulo qualquer e mostre na tela o valor de seno , cosseno e tangente desse ângulo
from math import radians , sin, cos, tan
angulo = int(input("Digite o valor do angulo: "))
radians = radians(angulo)
cos = cos(radians)
sin = sin(radians)
tan = tan(radians)
print(f"O angulo é de {angulo}\n e em cosseno é: {cos:.2f}\n e em seno é: {sin:.2f}\n e em tangente é: {tan:.2}\n")