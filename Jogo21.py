#Jogo21:
import random
J=10
Q=10
K=10
A=0
while True:
    #Variáveis;
    baralho=[[A,2,3,4,5,6,7,8,9,10,J,Q,K],[A,2,3,4,5,6,7,8,9,10,J,Q,K],[A,2,3,4,5,6,7,8,9,10,J,Q,K],[A,2,3,4,5,6,7,8,9,10,J,Q,K]]
    m_us=[]
    m_pc=[]
    P_us=0
    P_pc=0

    #Jogada do usuário;
    #Sortear primeira carta;
    x=random.randint(0,3)
    y=random.randint(0,len(baralho[x])-1)

    carta1=baralho[x][y]

    if carta1 == A:
        jog=str(input("O 'A' vale '1' ou '10'?")).strip().split()
        jog="".join(jog)

        if jog=='1':
            carta1=1
        
        elif jog == '10':
            carta1=10

        else:
            while True:
                print("Não entendi o'que você disse")
                jog=str(input("\nO 'A' vale '1' ou '10'?")).strip().split()
                jog="".join(jog)

                if jog =="1" or jog=="10":
                    carta1=int(jog)
                    break

                else:
                    continue

    m_us.append(carta1)
    del baralho[x][y]

    #Sortear segunda carta;
    x=random.randint(0,3)
    y=random.randint(0,len(baralho[x])-1)

    carta2=baralho[x][y]    

    if carta2 == A:
        jog=str(input("O 'A' vale '1' ou '10'?")).strip().split()
        jog="".join(jog)

        if jog=='1':
            carta2=1
        
        elif jog=='10':
            carta2=10

        else:
            while True:
                print("Não entendi o'que você disse")
                jog=str(input("\nO 'A' vale '1' ou '10'?")).strip().split()
                jog="".join(jog)

                if jog =="1" or jog=="10":
                    carta2=int(jog)
                    break

                else:
                    continue

    m_us.append(carta2)
    del baralho[x][y]

    #Verificar a pontuação;    
    for i in range(len(m_us)):
        P_us= P_us + m_us[i]

    print(f"Os valores das suas cartas são {m_us} e você possui {P_us} pontos")
    P_us=0

    #Comprar carta;
    jogada=str(input("\nDeseja comprar mais uma carta? Sim ou Não?")).lower().strip().split()
    jogada="".join(jogada)

    while True:
        if jogada == "sim":
            while True:
                x=random.randint(0,3)
                y=random.randint(0,len(baralho[x])-1)

                cartaN=baralho[x][y]

                if cartaN== A:
                    jog=str(input("O 'A' vale '1' ou '10'?")).strip().split()
                    jog="".join(jog)

                    if jog=='1':
                        cartaN=1
        
                    elif jog=='10':
                        cartaN=10

                    else:
                        while True:
                            print("Não entendi o'que você disse")
                            jog=str(input("\nO 'A' vale '1' ou '10'?")).lower().strip().split()
                            jog="".join(jog)

                            if jog =="1" or jog=="10":
                                cartaN=int(jog)
                                break

                            else:
                                continue

                m_us.append(cartaN)
                del baralho[x][y]

                #Comprar denovo, ou não;
                for i in range(len(m_us)):
                    P_us= P_us + m_us[i]

                if P_us >= 21:
                    print(f"Você possui {P_us} pontos e não pode comprar mais cartas")
                    break

                elif P_us <21:
                    print(f"Você possui {P_us} pontos")
                    jog=str(input("\nDeseja comprar mais uma carta? Sim ou Não?")).lower().strip().split()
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

                    if jog == "sim":
                        P_us=0
                        continue

                    elif jog == "não":
                        break
            break

        elif jogada == "não":
            break

        else:
            print("Não entendi o que você disse, você deseja jogar denovo? sim ou não?")
            continue

    #Jogada do computador;
    #Sortear primeira carta;
    x=random.randint(0,3)
    y=random.randint(0,len(baralho[x])-1)

    carta3=baralho[x][y]
    
    if carta3 == A:
        r=random.randint(0,1)
        
        if r == 0:
            carta3=1

        elif r ==1:
            carta3=10 

    m_pc.append(carta3)
    del baralho[x][y]
    
    #Sortear segunda carta;
    x=random.randint(0,3)
    y=random.randint(0,len(baralho[x])-1)

    carta4=baralho[x][y]

    if carta4 == A:
        r=random.randint(0,1)
        
        if r == 0:
            carta4=1

        elif r ==1:
            carta4=10

    m_pc.append(carta4)
    del baralho[x][y]

    d=random.randint(0,1)

    #Comprar uma nova carta, ou não;
    if d == 1:
        while True:
            x=random.randint(0,3)
            y=random.randint(0,len(baralho[x])-1)
         
            cartaN=baralho[x][y]

            if cartaN == A:
                for i in range(len(m_pc)):
                    P_pc = P_pc+m_pc[i]
                
                if P_pc >=12:
                    cartaN=1

                elif P_pc<=11:
                    cartaN=10

            m_pc.append(cartaN)
            del baralho[x][y]

            #Continuar comprando, ou não;
            P_pc=0
            for i in range (len(m_pc)):
                P_pc= P_pc+m_pc[i]

            if P_pc >= 21:
                break

            elif P_us <21:
                d=random.randint(0,1)

                if d == "1":
                    P_pc=0
                    continue

                elif d == 0:
                    break

    #Verificar resultado;
    P_us=0
    for i in range(len(m_us)):
        P_us= P_us + m_us[i]

    print(f"\nVocê possui {P_us} pontos")

    P_pc=0
    for i in range(len(m_pc)):
        P_pc= P_pc + m_pc[i]

    print(f"\nO adversário possui {P_pc} pontos")

    if P_pc < P_us <=21:
        print("\nVocê venceu")

    elif P_us < P_pc <=21:
        print("\nVocê perdeu")

    elif P_us==P_pc and P_us <=21:
        print("Deu empate") 

    elif P_us <=21< P_pc:
        print("Você venceu")

    elif P_pc <=21 < P_us:
        print("Você perdeu")

    elif P_us==P_pc and 21 < P_us:
        print("Nenhum dos dois venceu")

    elif P_us>21 and P_pc> 21:
        print("Nenhum dos dois venceu")

    #Jogar novamente, ou não;
    rep=str(input("\nDeseja jogar denovo? Sim ou Não?")).lower().strip().split()
    rep="".join(rep)

    while True:
        if rep != "sim" and rep!="não":
            rep=str(input("\nNâo entendi o que você disse, você deseja jogar denovo? Sim ou Não?")).lower().strip().split()
            rep="".join(rep)

        else:
            break

    if rep == "sim":
        continue

    else:
        break

#Fim de jogo.
print("\nFim de jogo")