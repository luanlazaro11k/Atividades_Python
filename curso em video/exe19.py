# Um professor quer sortear um dos seus alunos para apagar o quadro, Faça um programa que ajude ele, lendo um nome deles e escrevendo o nome escolhido
import random
alunos= ["Luan","Gustavo","Leticia","Lorrany"]
escolhido = random.choice(alunos)
print(f"O aluno escolhido foi {escolhido} e o mais gostoso é o {(alunos[0])}")