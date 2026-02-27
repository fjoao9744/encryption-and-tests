
# basic
# ==============================================================
import string

alfabeto = string.ascii_lowercase
chave = "ataque"
senha = "laranjalaranja"

def vigenere(senha, chave):
    nova_senha = ""
    senha_index = 0
    
    for letra in senha:
        p = alfabeto.index(letra)
        k = alfabeto.index(chave[senha_index % len(chave)])
        
        novo_index = (p + k) % 26
        nova_senha += alfabeto[novo_index]

        senha_index += 1

    return nova_senha

crypt = vigenere(senha, chave)

print(crypt)
# ==============================================================

# advanced
# ==============================================================
def vigenere02(senha, chave):
    nova_senha = []
    senha_index = 0
    
    for letra in senha:
        p = ord(letra) - ord('a')
        k = ord(chave[senha_index % len(chave)]) - ord('a')
        
        novo_index = (p + k) % 26
        nova_senha.append(chr(novo_index + ord('a')))

        senha_index += 1

    return "".join(nova_senha)

crypt = vigenere02(senha, chave)

print(crypt)

# ==============================================================

def decrypt(senha, chave):
    nova_senha = ""
    senha_index = 0
    
    for letra in senha:
        p = alfabeto.index(letra)
        k = alfabeto.index(chave[senha_index % len(chave)])
        
        novo_index = (p - k) % 26
        nova_senha += alfabeto[novo_index]

        senha_index += 1

    return nova_senha

print(decrypt(crypt, chave))