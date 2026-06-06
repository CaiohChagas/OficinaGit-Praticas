import random
def Avaliar_jogada(jogada, elemento, campo):
    if (campo[jogada] != "X") and (campo[jogada] != "O"):
        campo[jogada] = elemento

    elif campo[jogada] == "X" or campo[jogada] == "O":
        while True:
            if elemento == "X":
                print("Não foi possível jogar na casa selecionada\n")
                jogada = str(input("Em qual casa você deseja jogar? ")).strip().split()
                jogada = "".join(jogada)

                if jogada.isnumeric() == True:
                    if 1 <= int(jogada) <= 9:
                        jogada = int(jogada)

                    else:
                        print("Não foi possível jogar na casa selecionada\n")
                        continue

                else:
                    print("Não foi possível jogar na casa selecionada\n")
                    continue

            elif elemento =="O":
                jogada = random.randint(1, 9)

            if campo[jogada] != "X" and campo[jogada] != "O":
                campo[jogada] = elemento
                break

            else:
                continue

def Mostrar_tabuleiro(campo, lista):
    for a in range(3):
        lista_temp = []
        for b in range(3):
            if a == 0:
                lista_temp.append(campo[b + 1])

                if b == 2:
                    lista.append(lista_temp)

            elif a == 1:
                lista_temp.append(campo[b + 4])

                if b == 2:
                    lista.append(lista_temp)

            elif a == 2:
                lista_temp.append(campo[b + 7])

                if b == 2:
                    lista.append(lista_temp)

    for c in range(3):
        print(lista[c])
    
    lista.clear()
    print("")
    print("")

def Analisar_resultado(campo, elemento):
    if (campo[1] == elemento and campo[2] == elemento and campo[3] == elemento) or (campo[4] == elemento and campo[5] == elemento and campo[6] == elemento) or (campo[7] == elemento and campo[8] == elemento and campo[9] == elemento) or (campo[1] == elemento and campo[4] == elemento and campo[7] == elemento) or (campo[2] == elemento and campo[5] == elemento and campo[8] == elemento) or (campo[3] == elemento and campo[6] == elemento and campo[9] == elemento) or (campo[1] == elemento and campo[5] == elemento and campo[9] == elemento) or (campo[3] == elemento and campo[5] == elemento and campo[7] == elemento):
        return True
    
    elif any(str(i) in campo.values() for i in range(1, 10)):
        return False
    
    else:
        return "Empate"
    
def encerrar_partida(resultado, elemento):
    
    if (resultado == True) and (elemento == "O"):
        print("Você perdeu \n")

    elif  (resultado == True) and (elemento == "X"):
        print("Você venceu \n")

    elif resultado == "Empate":
        print("Empate")

    jog=str(input("\nDeseja jogar denovo? sim ou não? ")).lower().strip().split()
    jog="".join(jog)

    if jog!= "sim" and jog!="não":
        while True:
            print("Não entendi o'que você disse")
            jog=str(input("\nDeseja jogar denovo? sim ou não?")).lower().strip().split()
            jog="".join(jog)

            if jog =="sim" or jog=="não":
                break

            else:
                continue

    elif jog =="sim":
        return "sim"

    elif jog == "não":
        return "não"
    