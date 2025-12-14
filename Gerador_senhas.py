import random
import string

letras_minusculas = string.ascii_lowercase
letras_maiusculas = string.ascii_uppercase
numeros = string.digits
simbolos = "!@#$%^&*()-_+=[]{}|;:,.<>/?"
letras = letras_maiusculas + letras_minusculas

def gerar_senha():
    print("----------GERADOR DE SENHAS-----------")

    while True:
        try:
            tamanho = int(input("Digite o tamanho da senha desejada: "))
            if tamanho < 4:
                print("A senha deve ter pelo menos 4 caracteres")
            break
        except ValueError:
            print("Entrada inválida, digite apenas números")

    incluir_numeros = input("Deseja incluir numeros? (S/N)").upper()
    incluir_simbolos = input("Deseja incluir caracteres especiais? (S/N)").upper()

    base_caracteres = letras

    if incluir_numeros == "S":
        base_caracteres += numeros

    if incluir_simbolos == "S":
        base_caracteres += simbolos

    if not base_caracteres:
        print("A base de caracteres está vazia, impossivel gerar a senha")
        return

    senha = ""

    for _ in range(tamanho):
        caractere_aleatorio = random.choice(base_caracteres)
        senha += caractere_aleatorio

    print(f"A sua senha é: {senha}")

if __name__ == "__main__":
    gerar_senha()