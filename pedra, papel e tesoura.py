#valores
import random
val=["pedra", "papel", "tesoura"]

#partida
while True:
    jog_pc=val[random.randint(0,2)] 
    
    jog_us=str(input("pedra, papel ou tesoura? ")).lower().strip().split()
    
    if jog_us=="sair":
        break

    elif jog_us not in val:
        print("O dado inserido não é válido neste jogo ")
        continue

    elif (jog_us == "pedra" and jog_pc == "papel") or (jog_us == "papel" and jog_pc == "tesoura") or (jog_us == "tesoura" and jog_pc == "pedra"):
        print("Você perdeu")

    elif (jog_us == "pedra" and jog_pc == "tesoura") or (jog_us == "papel" and jog_pc == "pedra") or (jog_us == "tesoura" and jog_pc == "papel"):
        print("Você ganhou")

    elif (jog_us == jog_pc):
        print("Empate")
    
    else:
        print("Não foi possível achar um resultado")

print("Partida encerrada")