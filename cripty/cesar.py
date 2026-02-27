# basic
# =================================================================
import string

chave = 3
alfabeto = string.ascii_lowercase

senha = "smogon"

def cesar(senha, chave):
    nova_senha = ""
    for letra in senha:
        novo_index = (alfabeto.index(letra) + chave) % 26
        nova_senha += alfabeto[novo_index]

    return nova_senha

print(cesar(senha, chave))
# =================================================================

# advanced
# =================================================================
def cesar02(senha, chave):
    nova_senha = ""
    for letra in senha:
        base = ord('A') if letra.isupper() else ord('a')
        nova_letra = chr((ord(letra) - base + chave) % 26 + base)
        nova_senha += nova_letra
        
    return nova_senha

print(cesar02(senha, chave))
# =================================================================

def decrypt(senha, chave):
    nova_senha = ""
    for letra in senha:
        novo_index = (alfabeto.index(letra) - chave) % 26 # só subtrair envez de somar
        nova_senha += alfabeto[novo_index]

    return nova_senha

crypt = cesar02(senha, chave)
print(decrypt(crypt, chave))