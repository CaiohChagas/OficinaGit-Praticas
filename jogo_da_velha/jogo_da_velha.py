import funções
import random

campo={1:"1", 2:"2", 3:"3", 4:"4", 5:"5", 6:"6", 7:"7", 8:"8", 9:"9"}
lista = []

x=random.randint(0,1)
if x==0:
    print("O computador começa")

elif x==1:
    print("O jogador começa")

while True:
    if x==0:
        #Jogada do computador
        jogada_pc=random.randint(1,9)

        funções.Avaliar_jogada(jogada_pc, "O", campo)

        #Mostrar tabuleiro
        funções.Mostrar_tabuleiro(campo, lista)

        #Derrota do usuário/Empate
        resultado_pc = funções.Analisar_resultado(campo, "O")
        
        if (resultado_pc == True) or (resultado_pc == "Empate"):
            resultado = funções.encerrar_partida(resultado_pc, "O")

            if resultado == "sim":
                x=random.randint(0,1)
                campo={1:"1", 2:"2", 3:"3", 4:"4", 5:"5", 6:"6", 7:"7", 8:"8", 9:"9"}
                continue

            elif resultado == "não":
                break

    #Jogada do usuário
    elif x==1:
        while True:
            Jogada_us = str(input("Em qual casa você deseja jogar? ")).strip().split()
            Jogada_us = "".join(Jogada_us)
            if Jogada_us.isnumeric() == True:
                Jogada_us = int(Jogada_us)
                break

            else:
                print("Não entendi, ", end="")
                continue

        funções.Avaliar_jogada(Jogada_us, "X", campo)

        #Mostrar tabuleiro
        funções.Mostrar_tabuleiro(campo, lista)

    #Vitória do usuário/Empate
    resultado_us = funções.Analisar_resultado(campo, "X")

    if (resultado_us == True) or (resultado_us == "Empate"):
        resultado = funções.encerrar_partida(resultado_us, "X")

        if resultado == "sim":
            x=random.randint(0,1)
            campo={1:"1", 2:"2", 3:"3", 4:"4", 5:"5", 6:"6", 7:"7", 8:"8", 9:"9"}
            continue

        elif resultado == "não":
            break
   
    if x == 0:
        x += 1

    elif x == 1:
        x -= 1    

#Fim de jogo
print("\nFim de jogo")
