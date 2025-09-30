print("⚽: Olá! Eu sou o FIFABot, seu assistente de dúvidas sobre FIFA.")
print("Digite 'sair' para encerrar a conversa.\n")

while True:
    pergunta = input("Você: ").strip().lower()

    if pergunta == "sair":
        print("FIFABot: Até a próxima! Boa sorte nos gramados! 🏆")
        break

    # Respostas pré-definidas
    elif "ultimate team" in pergunta or "fut" in pergunta:
        print("⚽: O FIFA Ultimate Team (FUT) é o modo onde você monta seu próprio time com cartas de jogadores, participa de competições e gerencia sua equipe.")

    elif "química" in pergunta or "entrosamento" in pergunta:
        print("⚽: A química influencia o desempenho dos jogadores. Ela depende da posição correta, liga, nacionalidade e clube dos jogadores em campo.")

    elif "moeda" in pergunta or "coins" in pergunta or "dinheiro" in pergunta:
        print("⚽: Você ganha moedas (coins) jogando partidas, completando objetivos e vendendo jogadores no mercado de transferências.")

    elif "draft" in pergunta:
        print("⚽: O Draft é um modo onde você monta um time aleatório e tenta vencer até 4 partidas seguidas para ganhar recompensas melhores.")

    elif "modos de jogo" in pergunta or "carreira" in pergunta:
        print("⚽: FIFA possui vários modos, como Carreira (jogador ou técnico), Temporadas Online, FUT e Volta (futebol de rua).")

    elif "cartas" in pergunta or "jogadores" in pergunta:
        print("⚽: No FUT, os jogadores são representados por cartas com estatísticas. Existem cartas especiais como TOTW, TOTS e Icons.")

    elif "tática" in pergunta or "formação" in pergunta:
        print("⚽: A tática personalizada permite ajustar o estilo de jogo do seu time. Formações populares incluem 4-2-3-1 e 4-4-2, dependendo do seu estilo.")

    else:
        print("⚽: Hmmm... não entendi. Tente perguntar sobre Ultimate Team, química, moedas, draft, modos de jogo, cartas ou táticas.")
