# =======================================================
# JOGO DA VELHA (TIC-TAC-TOE) EM PYTHON
# =======================================================

# 1. Configuração Inicial do Tabuleiro
# O dicionário 'tabuleiro' usa números de 1 a 9 como chaves para as posições.
tabuleiro = {
    '7': ' ', '8': ' ', '9': ' ',
    '4': ' ', '5': ' ', '6': ' ',
    '1': ' ', '2': ' ', '3': ' '
}

# 2. Função para Desenhar o Tabuleiro
def desenhar_tabuleiro(tab):
    """Imprime o tabuleiro atual no terminal."""
    print('\n' + tab['7'] + ' | ' + tab['8'] + ' | ' + tab['9'])
    print('---------')
    print(tab['4'] + ' | ' + tab['5'] + ' | ' + tab['6'])
    print('---------')
    print(tab['1'] + ' | ' + tab['2'] + ' | ' + tab['3'] + '\n')

# 3. Função para Verificar a Vitória
def verificar_vitoria(tab, jogador):
    """Verifica se o jogador atual (X ou O) venceu o jogo."""

    # 8 Combinações de vitória: 3 horizontais, 3 verticais, 2 diagonais

    # Horizontais (Linhas):
    if (tab['7'] == tab['8'] == tab['9'] == jogador or  # Linha superior
        tab['4'] == tab['5'] == tab['6'] == jogador or  # Linha do meio
        tab['1'] == tab['2'] == tab['3'] == jogador):   # Linha inferior
        return True

    # Verticais (Colunas):
    elif (tab['7'] == tab['4'] == tab['1'] == jogador or  # Coluna esquerda
          tab['8'] == tab['5'] == tab['2'] == jogador or  # Coluna do meio
          tab['9'] == tab['6'] == tab['3'] == jogador):   # Coluna direita
        return True

    # Diagonais:
    elif (tab['7'] == tab['5'] == tab['3'] == jogador or  # Diagonal principal
          tab['1'] == tab['5'] == tab['9'] == jogador):   # Diagonal secundária
        return True

    return False

# 4. Função Principal do Jogo
def jogar_jogo():
    turno = 'X'
    contagem_jogadas = 0

    print("Bem-vindo ao Jogo da Velha!")
    print("As posições são numeradas de 1 a 9, começando no canto inferior esquerdo.")

    # O jogo termina no máximo em 9 jogadas (3x3)
    for i in range(10):
        desenhar_tabuleiro(tabuleiro)

        # Pede a jogada
        print(f"É a vez do jogador {turno}. Digite a posição (1-9) para jogar:")
        jogada = input()

        # Processa a jogada
        if jogada in tabuleiro and tabuleiro[jogada] == ' ':
            tabuleiro[jogada] = turno
            contagem_jogadas += 1
        else:
            print("\n🚨 Jogada inválida! Por favor, escolha uma posição vazia entre 1 e 9.")
            continue  # Volta para o início do loop sem contar a jogada nem alternar o turno

        # 5. Verifica Condição de Fim de Jogo (Vitória ou Empate)

        # Verifica a vitória a partir da 5ª jogada (mínimo necessário)
        if contagem_jogadas >= 5:
            if verificar_vitoria(tabuleiro, turno):
                desenhar_tabuleiro(tabuleiro)
                print(f"🎉🎉🎉 O JOGADOR {turno} VENCEU! PARABÉNS! 🎉🎉🎉")
                break

        # Verifica o empate na 9ª jogada (tabuleiro cheio e ninguém venceu)
        if contagem_jogadas == 9:
            desenhar_tabuleiro(tabuleiro)
            print("❌ O jogo terminou em EMPATE! ❌")
            break

        # 6. Alterna o Jogador
        turno = 'O' if turno == 'X' else 'X'

# =======================================================
# INICIAR O JOGO
# =======================================================
if __name__ == "__main__":
    jogar_jogo()
