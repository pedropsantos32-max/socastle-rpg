print("====== SEJA BEM-VINDO AO SOCASTLE ======")

nome = input("\nQual seu nome pequeno aventureiro? ")
idade = (input("Qual sua idade? "))

print(f"Olá {nome}, o jogo já irá começar...")
print("Totalizamos e você tem 100% de vida.")

vida = 100

import time
print("\nCarregando sistema...")
time.sleep(3)
print(f"A sua aventura começa agora {nome}!")

print("\nO castelo está sobre ataque")
print("monstros invadiram o local e estão destuindo tudo.")

print("Você está correndo perigo e se encontra encurralado...")
print("Há uma mulher na sua frente correndo")
print("Ela já está se aproximando da porta, até que ela tropeça...")

ajuda = input("\nVocê tem a opção de poder ajudar, \nvocê vai ajudá-la? (sim/não) ").lower()

if ajuda == "sim":
    print("\nVocê corre até ela e ajuda a se levantar, mas o monstro está logo atrás de você...")
    print("A criatura está prestes a te pegar...")
    time.sleep(2)
    print("\nO grande mago KOOF ataca o monstro, mas fica sem forças...")
    print("Ao atacar a criatura ele acaba sumindo no espaço.")
    import time
    time.sleep(3)
    print("\nMais adiante você entra na floresta sombria.")

elif ajuda in ["não", "nao"]:
    print("\nVocê se salvou sem hesitar, você ficou a salvo.")
    print("Mas...")
    time.sleep(2)
    print("Uma criatura surge diante de você!")

else:
    print("Resposta inválida!")
    exit()

# Parte da emoção (agora fora do erro)
emocao = input("\nVocê sente (raiva / medo / coragem/ esperança)? ").lower()

raiva = 0
medo = 0
coragem = 0
esperanca = 0

if emocao == "raiva":
    raiva += 1
elif emocao == "medo":
    medo += 1
elif emocao == "coragem":
    coragem += 1
elif emocao == "esperança":
    esperanca += 1
import time
time.sleep(3)
print("\n=== O MUNDO COMEÇA A MUDAR... ===\n")


if raiva > 0:
    print("O céu fica vermelho.")
    print("A criatura parece mais feroz.")
    print("Você sente mais força, mas menos controle.")
    print("Você ataca o monstro sem exitar.")

elif medo > 0:
    print("Uma névoa cobre a floresta.")
    print("Sombras se movem ao seu redor.")
    print("Você evita confrontos diretos.")
    print("O monstro ataca você e foge.")
    vida -= 30
    print("Você perdeu 30% de vida.")
    print(f"\n❤️ Vida atual: {vida}%")

elif coragem > 0:
    print("Uma luz ilumina os corredores.")
    print("A criatura fica confusa com sua postura.")
    print("Você enfrenta o perigo com equilíbrio.")
    print("A criatura foge e você trilha seu caminho.")
    vida -= 5
    print("Você perdeu 5% de vida.")
    print(f"\n❤️ Vida atual: {vida}%")

elif esperanca > 0:
    print("Flores começam a nascer no chão destruído.")
    print("A criatura recua ao ver o brilho.")
    print("Você sente que está a salvo e segue o caminho.")

import time
time.sleep(2)
#monstro aparece
print("Você olha para cima e monstros voando.")
monstro = input(f"\nVocê tem a opção de: (fugir/esconder/lutar), qual você escolhe {nome}? ").lower()

if monstro == "fugir":
    print("Você corre por entre as árvores.")
    print("Os monstros observam um movimento.")
    print("Árvores sombrias se mexem tentando te aprisionar.")
    import time
    print("Até que... você cai dentro de uma caverna subterrânea.")
    vida -= 30
    print("Você perdeu 30% de vida.")
    print(f"\n❤️ Vida atual: {vida}%")
    
elif monstro == "lutar":
    print("Você cria coragem e enfrenta o monstro!")
    print("Com armas e substâncias mágicas você afasta as criaturas.")
    vida -= 20
    print("Você venceu, mas perdeu 20% de vida.")
    print(f"\n❤️ Vida atual: {vida}%")
    import time
    time.sleep(3)
    print("Você encontra uma caverna e entra.")
    
elif monstro == "esconder":
    print("Você tenta se esconder...")
    print("O monstro se aproxima para te pegar.")
    print("Você corre pela floresta.")
    print("Árvores sombrias se erguem e tentam te prender, mas...")
    print("\nVocê acaba caindo dentro de uma caverna.")
    vida -= 30
    print("O monstro quase te pega. Você perdeu 30% de vida.")
    print(f"\n❤️ Vida atual: {vida}%")
    
else:
    print("Você hesitou e foi atacado!")
    vida -= 40

import time
time.sleep(2)

print("\nTudo está escuro. Mas existe uma pequena luz distante.")
caverna = input(f"Escolha o que você quer fazer {nome} (investigar/procurar saida)?").lower()

if caverna == "investigar":
    print("\nVocê se aproxima da luz.")
    print("Tudo está calmo e tranquilo. Até que...")
    print("Você encontra um livro antigo escrito - livro de magia.")
    print("Você fica curioso, tudo ali pode mudar.")
    livro = input(f"\nO que você vai fazer {nome} (abrir/guardar)").lower()
    if livro == "abrir":
        print("\nUm grande barulho e terremoto chaga na caverna.")
        print("uma luz surge fortemente capaz de te cegar.")
        print("Você fecha os olhos e abre com cuidado...")
        import time
        time.sleep(3)
        print("\nVocê avista o Mago KOOF, ele surge do espaço tempo.")
        print("Ele está ferido e sem forças.")
        print("\nO livro começa a abrir sozinho e para em uma folha específica.")
        print("Você pega o livro e vê escrito: Porção de cura siga intruções...")
        print("Você segue as intruções e o Mago toma ela.")
        print("Algo inédito acontece. Ele instantaneamente se recupera!")
        print("Com as forças recuperadas o Mago KOOF agradece e te teletransporta para fora.")
elif caverna == "Procurar saida":
    print("\nVocê procura saída e acaba se perdendo no caminho.")
    print("Você já não tem tantos suprimentos e está ferido.")
    print("Com medo você acaba tropeçando em um livro")
    print("O livro está escrito - livro de magia")
    import time
    time.sleep(4)
    print("\nUm grande barulho e terremoto chaga na caverna.")
    print("uma luz surge fortemente capaz de te cegar.")
    print("\nVocê fecha os olhos e abre com cuidado...")
    import time
    time.sleep(4)
    print("Você avista o Mago KOOF, ele surge do espaço tempo.")
    print("Ele está ferido e sem forças.")
    print("\nO livro começa a abrir sozinho e para em uma folha específica.")
    print("Você pega o livro e vê escrito: Porção de cura siga intruções...")
    print("Você segue as intruções e o Mago toma ela.")
    print("Algo inédito acontece. Ele instantaneamente se recupera!")
    print("Com as forças recuperadas o Mago KOOF agradece e te teletransporta para fora.")
else:
    print("\nindecisão custa caro")
    vida -= 10
    print(f"\n❤️ Vida final: {vida}%")

#Lado de fora
print("Você está na floresta, mas de frente para uma cidade.")

cidade = input("\nVocê tem coragem para uma nova aventura? (sim/não)").lower()
if cidade == "sim":
    print(F"\nBoa aventura {nome}, nos vemos no CAPÍTULO 2")
elif cidade == "não":
    print(f"\nVocê retora para a floresta... Contínuação no CAPÍTULO 2")

else:
    print("RESPOSTA INVALIDA!")
  
print(f"\n❤️ Vida final: {vida}%")

        
