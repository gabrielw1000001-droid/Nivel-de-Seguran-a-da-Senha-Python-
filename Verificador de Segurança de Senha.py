import string

def verificar_senha(senha):
    pontos = 0

    if len(senha) >= 8:
        pontos += 1
    if len(senha) >= 12:
        pontos += 1

    if any(c.islower() for c in senha):
        pontos += 1

    if any(c.isupper() for c in senha):
        pontos += 1

    if any(c.isdigit() for c in senha):
        pontos += 1

    if any(c in string.punctuation for c in senha):
        pontos += 1

    if pontos <= 2:
        return "Fraca"
    elif pontos <= 4:
        return "Média"
    elif pontos <= 5:
        return "Forte"
    else:
        return "Muito Forte"

senha = input("Digite uma senha: ")
resultado = verificar_senha(senha)

print(f"Nível de segurança: {resultado}")