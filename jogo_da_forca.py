import random
#Lista de palavras/Encontrar letra
lista = ["claro", "amargo", "obtuso", "elefante", "maravilha", "luminaria", "teclado", "montanha", "dinheiro", "exemplo", "cachorro", "paralelepipedo", "hipopotamo", "abacaxi", "respeito", "jogador", "felicidade", "galaxia", "eletronico", "pneumonia", "velocidade"]

def find_all_occurrences(string, char):
    return [i for i, letter in enumerate(string) if letter == char]

#Início do jogo
while True:
    #Sortear palavra/Número de falhas
    sort = lista[random.randint(0, len(lista)-1)]
    falhas = 8
    palavra=[]
    conjunto=[]

    for i in range (len(sort)):
        palavra.append("")

    while True:
        #Inserir letra
        print(f"Faltam {palavra.count('')} letras para completar a palavra\n")
        print(f"Número de falhas restantes : {falhas}\n")

        if palavra.count('') < len(palavra):
            print(f"{palavra}\n")

        print(f"Letras Inseridas: {conjunto}\n")

        letra = str(input(f"Insira alguma letra: ")).lower().strip().split()
        letra = "".join(letra)

        #Trat_erro/Verificar valor incorreto
        if (len(letra) > 1) or (letra.isalpha() == False):
            while True:
                print("\nNenhuma letra foi inserida \n")

                letra = str(input(f"Insira alguma letra: ")).lower().strip().split()
                letra = "".join(letra)

                if (len(letra) > 1) and (letra.isalpha() == False):
                    continue

                elif (len(letra) == 1) and (letra.isalpha() == True):
                    break

        #Letras erradas
        if letra not in sort:
            conjunto.append(letra)
            
            if falhas == 8:
                print("Você errou uma letra\n")
                falhas = falhas -1
            
            else:
                print("Você errou mais uma letra\n")
                falhas = falhas - 1

        #Letras corretas
        elif letra in sort:
            if sort.count(letra) == 1:
                palavra[sort.find(letra)] = letra
                conjunto.append(letra)

            if sort.count(letra) > 1:
                ocorrencias = find_all_occurrences(sort, letra)

                for i in range(sort.count(letra)):
                    palavra[ocorrencias[i]] = letra

                conjunto.append(letra)

        #Fim de jogo
        if falhas == 0:
            print(f"\nVocê errou a palavra \n\nA palavra selecionada era '{sort}'\n")
            break

        elif "" not in palavra:
            print(f"\nVocê Acertou a palavra\n\nA palavra selecionada era '{sort}'\n")
            break

    #Reiniciar jogo
    resp = str(input("Deseja jogar novamente? sim ou não? ")).lower().strip().split()
    resp = "".join(resp)

    #trar_erro/Verificar valor inserido
    if (resp != "sim") and (resp != "não"):
            while True:
                print("\nResposta não inserida \n")

                resp = str(input(f"Deseja jogar novamente? sim ou não? ")).lower().strip().split()
                resp = "".join(resp)

                if (resp != "sim") and (resp != "não"):
                    continue

                elif (resp == "sim" ) or (resp == "não"):
                    break    

    if resp =="sim":
        continue

    elif resp == "não":
        break

print("Fim de jogo")