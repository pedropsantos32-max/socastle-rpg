import time


# ==============================
# UTILITÁRIOS
# ==============================

def limitar_vida(valor: int) -> int:
    """Garante que a vida permaneça entre 0 e 100."""
    return max(0, min(100, valor))


def alterar_vida(vida: int, valor: int) -> int:
    """Altera a vida e aplica limite automaticamente."""
    vida += valor
    return limitar_vida(vida)


def pausa(segundos: int = 2):
    """Pausa padrão para manter ritmo narrativo."""
    time.sleep(segundos)


# ==============================
# INTRODUÇÃO
# ==============================

def introducao():
    print("====== SEJA BEM-VINDO AO SOCASTLE ======\n")

    nome = input("Qual seu nome pequeno aventureiro? ")
    idade = input("Qual sua idade? ")

    print(f"\nOlá {nome}, o jogo já irá começar...")
    print("Totalizamos e você tem 100% de vida.")

    pausa(2)
    print("\nCarregando sistema...")
    pausa(3)

    print(f"\nA sua aventura começa agora {nome}!")
    return nome


# ==============================
# PRIMEIRA ESCOLHA
# ==============================

def escolha_ajuda():
    print("\nO castelo está sobre ataque.")
    print("Monstros invadiram o local e estão destruindo tudo.")
    print("Você está encurralado.")
    print("Uma mulher tropeça à sua frente...")

    escolha = input("\nVocê vai ajudá-la? (sim/não) ").lower()

    if escolha == "sim":
        print("\nVocê corre até ela...")
        pausa()
        print("O grande mago KOOF ataca o monstro e desaparece.")
        pausa(3)
        print("\nVocê entra na floresta sombria.")

    elif escolha in ["não", "nao"]:
        print("\nVocê se salva sem hesitar...")
        pausa()
        print("Uma criatura surge diante de você!")

    else:
        print("Resposta inválida!")
        exit()


# ==============================
# SISTEMA DE EMOÇÃO
# ==============================

def sistema_emocao(vida: int) -> int:
    emocao = input(
        "\nVocê sente (raiva / medo / coragem / esperança)? "
    ).lower()

    print("\n=== O MUNDO COMEÇA A MUDAR... ===\n")
    pausa(2)

    if emocao == "raiva":
        print("O céu fica vermelho.")
        print("Você sente mais força, mas menos controle.")

    elif emocao == "medo":
        print("Uma névoa cobre a floresta.")
        print("Você é atacado e o monstro foge.")
        vida = alterar_vida(vida, -30)
        print("Você perdeu 30% de vida.")

    elif emocao == "coragem":
        print("Uma luz ilumina o caminho.")
        print("A criatura foge.")
        vida = alterar_vida(vida, -5)
        print("Você perdeu 5% de vida.")

    elif emocao in ["esperanca", "esperança"]:
        print("Flores nascem no chão destruído.")
        print("A criatura recua.")

    else:
        print("Você hesita diante do caos.")

    print(f"\n❤️ Vida atual: {vida}%")
    return vida


# ==============================
# CONFRONTO
# ==============================

def confronto(nome: str, vida: int) -> int:
    print("\nMonstros voam sobre você.")
    escolha = input(
        f"\nO que você faz {nome}? (fugir/esconder/lutar) "
    ).lower()

    if escolha == "fugir":
        print("Você corre pela floresta e cai em uma caverna.")
        vida = alterar_vida(vida, -30)

    elif escolha == "lutar":
        print("Você enfrenta os monstros e vence.")
        vida = alterar_vida(vida, -20)

    elif escolha == "esconder":
        print("Você tenta se esconder, mas acaba ferido.")
        vida = alterar_vida(vida, -30)

    else:
        print("Você hesitou e foi atacado!")
        vida = alterar_vida(vida, -40)

    print(f"\n❤️ Vida atual: {vida}%")
    return vida


# ==============================
# CAVERNA
# ==============================

def caverna(nome: str, vida: int) -> int:
    print("\nTudo está escuro, mas há uma pequena luz distante.")
    escolha = input(
        f"O que você quer fazer {nome}? (investigar/procurar saida) "
    ).lower()

    if escolha in ["investigar", "procurar saida"]:
        pausa(3)
        print("\nVocê encontra um livro antigo de magia.")
        pausa(3)
        print("\nO Mago KOOF surge ferido.")
        print("Você prepara a poção de cura.")
        print("Ele se recupera e te teletransporta para fora.")

    else:
        print("\nIndecisão custa caro.")
        vida = alterar_vida(vida, -10)

    print(f"\n❤️ Vida atual: {vida}%")
    return vida


# ==============================
# FINAL DO CAPÍTULO
# ==============================

def final_capitulo(nome: str, vida: int):
    pausa(3)
    print("\nVocê está diante de uma cidade desconhecida.")
    escolha = input("\nVocê tem coragem para continuar? (sim/não) ").lower()

    if escolha == "sim":
        print(f"\nBoa aventura {nome}, nos vemos no CAPÍTULO 2.")
    elif escolha in ["não", "nao"]:
        print(f"\nVocê retorna para a floresta... CAPÍTULO 2 continua.")
    else:
        print("Resposta inválida.")

    print(f"\n❤️ Vida final: {vida}%")


# ==============================
# EXECUÇÃO PRINCIPAL
# ==============================

def main():
    vida = 100
    nome = introducao()
    escolha_ajuda()
    vida = sistema_emocao(vida)
    vida = confronto(nome, vida)
    vida = caverna(nome, vida)
    final_capitulo(nome, vida)


if __name__ == "__main__":
    main()
