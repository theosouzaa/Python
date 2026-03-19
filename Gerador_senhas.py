import string
import secrets

def gerar_senha(tamanho=12, usar_maiusculas=True, usar_minusculas=True,
                usar_numeros=True, usar_simbolos=True):
    
    if tamanho < 4:
        raise ValueError("A senha deve ter pelo menos 4 caracteres.")

    caracteres = ""
    senha = []

    if usar_maiusculas:
        caracteres += string.ascii_uppercase
        senha.append(secrets.choice(string.ascii_uppercase))

    if usar_minusculas:
        caracteres += string.ascii_lowercase
        senha.append(secrets.choice(string.ascii_lowercase))

    if usar_numeros:
        caracteres += string.digits
        senha.append(secrets.choice(string.digits))

    if usar_simbolos:
        caracteres += string.punctuation
        senha.append(secrets.choice(string.punctuation))

    if not caracteres:
        raise ValueError("Selecione pelo menos um tipo de caractere.")

    # Preenche o restante da senha
    for _ in range(tamanho - len(senha)):
        senha.append(secrets.choice(caracteres))

    # Embaralha a senha para não ficar previsível
    secrets.SystemRandom().shuffle(senha)

    return ''.join(senha)

def menu():
    print("=== GERADOR DE SENHAS ===")

    tamanho = int(input("Tamanho da senha: "))

    usar_maiusculas = input("Incluir letras maiúsculas? (s/n): ").lower() == 's'
    usar_minusculas = input("Incluir letras minúsculas? (s/n): ").lower() == 's'
    usar_numeros = input("Incluir números? (s/n): ").lower() == 's'
    usar_simbolos = input("Incluir símbolos? (s/n): ").lower() == 's'

    senha = gerar_senha(
        tamanho,
        usar_maiusculas,
        usar_minusculas,
        usar_numeros,
        usar_simbolos
    )

    print("\n🔐 Senha gerada:", senha)

if __name__ == "__main__":
    menu()