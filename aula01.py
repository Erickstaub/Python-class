# - - - Atividade 04 - - -
import math 
from datetime import date
import time
print("Ola aluno ao sistema de media de notas!")
nome = input("Por favor digite seu nome completo: ")
if(len(nome) < 3):
    while True:
        print("Digite corretamente seu nome!")
        nome = input("Por favor digite seu nome completo: ")
        if(len(nome)> 3):
            break



professor = input("Por favor digite o nome de seu professor: ")
if(len(professor) < 3):
    while True:
        print("Digite corretamente o nome de seu professor!")
        professor = input("Por favor digite o nome de seu professor: ")
        if(len(professor) > 3):
            break

materia = input("Por favor digite a sua materia: ")
if(len(materia) < 2):
    while True:
        print("Digite corretamente a sua materia!")
        materia = input("Por favor digite a sua materia: ")
        if(len(materia) >= 2):
            break


nota1 = input("para tira as media das notas por favor insira as sua 4 notas "+"\n"+"Sua nota 1: ")
n1 = int(nota1)
if(n1 > 10 or n1 < 0 or math.isnan(n1)):
    while True:
        print("Digite corretamente sua nota!")
        nota1 = input("Sua nota 1: ")
        n1 = int(nota1)
        if(n1 < 10 and n1 > 0):
            break

nota2 = input("Sua nota 2: ")
n2 = int(nota2)
if(n2 > 10 or n2 < 0 or math.isnan(n2)):
    while True:
        print("Digite corretamente sua nota")
        nota2 = input("Sua nota 2: ")
        n2 = int(nota2)
        if(n2 < 10 and n2 > 0):
            break

nota3 = input("Sua nota 3: ")
n3 = int(nota3)
if(n3 > 10 or n3 < 0 or math.isnan(n3)):
    while True:
        print("Digite corretamente sua nota")
        nota3 = input("Sua nota 3: ")
        n3 = int(nota3)
        if(n3 <10 and n3> 0):
            break

nota4 = input("Sua nota 4: ")
n4 = int(nota1)
if(n4 > 10 or n4 < 0 or math.isnan(n4)):
    while True:
        print("Digite corretamente sua nota")
        nota4 = input("Sua nota 4: ")
        n4 = int(nota1)
        if(n4 < 10 and n4>0):
            break
status = "APROVADO" if ((n1+n2+n3+n4) / 4) >= 6 else "REPROVADO"


def carregando():
    print("Carregando", end="")
    for i in range(3):
        time.sleep(1)
        print(".", end="")
    print("\n")
carregando()

print(f"{"-"*50}\nAluno: {nome}     Data: {date.today()}\nProfessor: {professor}     Materia: {materia}\nMEDIA: {(n1+n2+n3+n4) / 4}          Status: {status}\n{"-"*50}")


# - - -  - - - - -   - - -