import string

alfabeto = string.ascii_lowercase.replace("j", "")

# ========== PREPARAR MATRIZ ==========
def playfair_matriz(chave):
    # remove o J
    chave = chave.replace("j", "i")
    
    # remove letras repetidas
    nova_chave = ""
    for letra in chave: 
        if letra not in nova_chave:
            nova_chave += letra

    # completa a string
    for letra in alfabeto:
        if letra not in nova_chave:
            nova_chave += letra

    # gera a matriz
    matriz = []
    for i in range(0, 25, 5):
        matriz.append(list(nova_chave[i:i+5]))

    return matriz

def print_matriz(matriz):
    for linha in matriz:
        print(" ".join(linha))

def buscar_matriz(matriz, el):
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == el:
                return (i, j)

# ========== PREPARAR SENHA ==========
def playfair_senha(senha):
    nova_senha = []

    i = 0
    while i < len(senha):
        v1 = senha[i]

        if i + 1 >= len(senha): # se for o ultimo
            nova_senha.append(v1 + "x")
            break

        v2 = senha[i+1]

        if v1 == v2:
            if v1 == "x":
                nova_senha.append(v1 + "q")
            else:
                nova_senha.append(v1 + "x")

            i += 1 # passa pro proximo

        else:
            nova_senha.append(v1 + v2)
            i += 2

    return nova_senha

# ========== ENCRYPTAR ==========
def playfair(senha_par, chave_matriz):
    pares = []

    for par in senha_par:
        i1 = buscar_matriz(chave_matriz, par[0])
        i2 = buscar_matriz(chave_matriz, par[1])

        if i1[0] == i2[0]:
            n1_col = (i1[1] + 1) % 5
            n1 = (i1[0], n1_col)
            n2_col = (i2[1] + 1) % 5
            n2 = (i2[0], n2_col)

        elif i1[1] == i2[1]:
            n1_line = (i1[0] + 1) % 5
            n1 = (n1_line, i1[1])
            n2_line = (i2[0] + 1) % 5
            n2 = (n2_line, i2[1])

        else: # regra do retangulo
            n1 = (i1[0], i2[1])
            n2 = (i2[0], i1[1])

        pares.append(n1)
        pares.append(n2)

    nova_senha = [chave_matriz[p1][p2] for p1, p2 in pares]

    return "".join(nova_senha)

# ========== DECRYPT ==========
def playfair_decrypt(encrypt, chave_matriz):
    pares = []

    encrypt_pares = [encrypt[i:i+2] for i in range(0, len(encrypt), 2)]
    
    for par in encrypt_pares:
        i1 = buscar_matriz(chave_matriz, par[0])
        i2 = buscar_matriz(chave_matriz, par[1])

        # mesma linha
        if i1[0] == i2[0]:
            n1_col = (i1[1] - 1) % 5
            n1 = (i1[0], n1_col)

            n2_col = (i2[1] - 1) % 5
            n2 = (i2[0], n2_col)

        # mesma coluna
        elif i1[1] == i2[1]:
            n1_line = (i1[0] - 1) % 5
            n1 = (n1_line, i1[1])

            n2_line = (i2[0] - 1) % 5
            n2 = (n2_line, i2[1])

        # retângulo
        else:
            n1 = (i1[0], i2[1])
            n2 = (i2[0], i1[1])

        pares.append(n1)
        pares.append(n2)

    nova_senha = [chave_matriz[p1][p2] for p1, p2 in pares]

    return "".join(nova_senha)

# ========== RODANDO ==========
if __name__ == "__main__":
    chave = "gaveta"

    chave_matriz = playfair_matriz(chave)

    senha = "programador"

    senha_pares = playfair_senha(senha)
    print_matriz(chave_matriz)

    encrypt = playfair(senha_pares, chave_matriz)
    decrypt = playfair_decrypt(encrypt, chave_matriz)
    print(encrypt)
    print(decrypt)
    