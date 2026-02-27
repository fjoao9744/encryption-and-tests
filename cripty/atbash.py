import string

alfabeto = string.ascii_lowercase

senha = "smogon"

def atbash(senha):
    nova_senha = ""

    for letra in senha:
        indice = alfabeto.index(letra)
        nova_senha += alfabeto[25 - indice]
        print(letra, indice, alfabeto[25 - indice], 25 - indice)

    return nova_senha

def decrypt(senha):
    nova_senha = ""

    for letra in senha:
        indice = alfabeto.index(letra)
        nova_senha += alfabeto[25 - indice]

    return nova_senha

senha_encrypt = atbash(senha)

print(senha_encrypt)
print(decrypt(senha_encrypt))
