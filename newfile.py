import random
 
 


def jogo_adivinhacao():
    numero_secreto = random.randint(1, 100)  # Número entre 1 e 100
    tentativas = 0
    palpite = 0

    print("Bem-vindo ao Jogo de Adivinhação!")
    print("Tente adivinhar o número entre 1 e 100.\n")

    while palpite != numero_secreto:
        try:
            palpite = int(input("Digite seu palpite: "))
        except ValueError:
            print("Por favor, digite um número válido!")
            continue

        tentativas += 1

        if palpite < numero_secreto:
            print("Muito baixo! Tente novamente.\n")
        elif palpite > numero_secreto:
            print("Muito alto! Tente novamente.\n")
        else:
            print(f"Parabéns! Você acertou em {tentativas} tentativas!\n")

# Executa o jogo
if __name__ == "__main__":
    jogo_adivinhacao()
    