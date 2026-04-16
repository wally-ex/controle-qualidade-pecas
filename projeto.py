def validar_peca(peca):
    erros = []

    if not (95 <= peca["peso"] <= 105):
        erros.append("Peso fora do padrão")

    if peca["cor"] != "azul" and peca["cor"] != "verde":
        erros.append("Cor inválida")

    if not (10 <= peca["comprimento"] <= 20):
        erros.append("Comprimento fora do padrão")

    if len(erros) == 0:
        return True, None
    else:
        return False, erros


aprovadas = []
reprovadas = []

caixas = []
caixa_atual = []


while True:
    print("\n--- MENU ---")
    print("1 - Cadastrar peça")
    print("2 - Listar peças")
    print("3 - Remover peça")
    print("4 - Ver caixas")
    print("5 - Relatório")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("\n--- Cadastro de Peça ---")

        id_peca = input("Digite o ID: ")
        peso = float(input("Digite o peso: "))
        cor = input("Digite a cor: ")
        comprimento = float(input("Digite o comprimento: "))

        peca = {
            "id": id_peca,
            "peso": peso,
            "cor": cor,
            "comprimento": comprimento
        }

        aprovado, erros = validar_peca(peca)

        if aprovado:
            aprovadas.append(peca)
            caixa_atual.append(peca)

            print("Peça aprovada")

            if len(caixa_atual) == 10:
                caixas.append(caixa_atual)
                print("Caixa fechada com 10 peças!")
                caixa_atual = []
        else:
            peca["erros"] = erros
            reprovadas.append(peca)
            print("Peça reprovada:", erros)

    elif opcao == "2":
        print("\n--- TODAS AS PEÇAS ---")

        if len(aprovadas) == 0 and len(reprovadas) == 0:
            print("Nenhuma peça cadastrada")
        else:
            print("\nAprovadas:")
            for p in aprovadas:
                print(p)

            print("\nReprovadas:")
            for p in reprovadas:
                print(p)

    elif opcao == "3":
        print("\n--- REMOVER PEÇA ---")

        id_remover = input("Digite o ID da peça: ")

        removido = False

        # remover das aprovadas
        for p in aprovadas:
            if p["id"] == id_remover:
                aprovadas.remove(p)

                if p in caixa_atual:
                    caixa_atual.remove(p)

                removido = True
                print("Peça removida das aprovadas")
                break

        # remover das reprovadas
        if not removido:
            for p in reprovadas:
                if p["id"] == id_remover:
                    reprovadas.remove(p)
                    removido = True
                    print("Peça removida das reprovadas")
                    break

        if not removido:
            print("Peça não encontrada")

    elif opcao == "4":
        print("\n--- CAIXAS FECHADAS ---")

        if len(caixas) == 0:
            print("Nenhuma caixa fechada")
        else:
            for i, caixa in enumerate(caixas):
                print(f"Caixa {i+1}: {len(caixa)} peças")

    elif opcao == "5":
        print("\n--- RELATÓRIO ---")
        print("Total aprovadas:", len(aprovadas))
        print("Total reprovadas:", len(reprovadas))
        print("Caixas utilizadas:", len(caixas))

    elif opcao == "0":
        print("Encerrando...")
        break

    else:
        print("Opção inválida")