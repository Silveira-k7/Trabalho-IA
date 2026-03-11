import random
import time

# Definindo variáveis
tamanho = 5
agente_a = 'A'
agente_b = 'B'
limpo = 'limpo'
sujo = 'sujo'


def criar_ambiente():
    ambiente = []
    for _ in range(tamanho):
        linha = []
        for _ in range(tamanho):
            linha.append(random.choice([limpo, sujo]))
        ambiente.append(linha)
    return ambiente


def copiar_ambiente(ambiente):
    copia = []
    for linha in ambiente:
        copia.append(linha[:])
    return copia


def mostrar_na_tela(ambiente):
    for sala in ambiente:
        print(sala)
    print()


def mostrar_com_dois_agentes(ambiente, linha_a, coluna_a, linha_b, coluna_b):
    for i in range(tamanho):
        linha_print = ambiente[i][:]
        if i == linha_a:
            linha_print[coluna_a] = agente_a
        if i == linha_b:
            if linha_print[coluna_b] == agente_a:
                linha_print[coluna_b] = 'AB'
            else:
                linha_print[coluna_b] = agente_b
        print(linha_print)
    print()


def mostrar_passo(ambiente, linha, coluna, simbolo):
    centro_linha, centro_coluna = posicao_inicial_central()
    if simbolo == agente_a:
        mostrar_com_dois_agentes(ambiente, linha, coluna, centro_linha, centro_coluna)
    else:
        mostrar_com_dois_agentes(ambiente, centro_linha, centro_coluna, linha, coluna)
    time.sleep(0.2)


def existe_sujeira(ambiente):
    for linha in ambiente:
        if sujo in linha:
            return True
    return False


def contar_salas_sujas(ambiente):
    total = 0
    for linha in ambiente:
        for sala in linha:
            if sala == sujo:
                total += 1
    return total


def posicao_inicial_central():
    # Linha 3, coluna 3 (índice 2,2)
    return 2, 2


def movimentos_validos(linha, coluna):
    candidatos = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    validos = []
    for dl, dc in candidatos:
        nl = linha + dl
        nc = coluna + dc
        if 0 <= nl < tamanho and 0 <= nc < tamanho:
            validos.append((nl, nc))
    return validos


def aspirador_a(ambiente):
    # Estratégia A: movimentação aleatória (4 direções)
    linha, coluna = posicao_inicial_central()
    movimentos = 0

    mostrar_passo(ambiente, linha, coluna, agente_a)

    while existe_sujeira(ambiente):
        if ambiente[linha][coluna] == sujo:
            ambiente[linha][coluna] = limpo

        opcoes = movimentos_validos(linha, coluna)
        linha, coluna = random.choice(opcoes)
        movimentos += 1
        mostrar_passo(ambiente, linha, coluna, agente_a)

    return movimentos


def distancia_euclidiana(l1, c1, l2, c2):
    return ((l2 - l1) ** 2 + (c2 - c1) ** 2) ** 0.5


def sala_suja_mais_proxima(ambiente, linha_atual, coluna_atual):
    melhor_sala = None
    melhor_distancia = None

    for l in range(tamanho):
        for c in range(tamanho):
            if ambiente[l][c] == sujo:
                d = distancia_euclidiana(linha_atual, coluna_atual, l, c)
                if melhor_distancia is None or d < melhor_distancia:
                    melhor_distancia = d
                    melhor_sala = (l, c)

    return melhor_sala


def proximo_passo_para_alvo(linha, coluna, alvo_linha, alvo_coluna):
    # Move 1 passo por vez em 4 direções
    if linha < alvo_linha:
        return linha + 1, coluna
    if linha > alvo_linha:
        return linha - 1, coluna
    if coluna < alvo_coluna:
        return linha, coluna + 1
    if coluna > alvo_coluna:
        return linha, coluna - 1
    return linha, coluna


def aspirador_b(ambiente):
    # Agente reativo simples: vai até a sujeira mais próxima
    linha, coluna = posicao_inicial_central()
    movimentos = 0

    mostrar_passo(ambiente, linha, coluna, agente_b)

    while existe_sujeira(ambiente):
        if ambiente[linha][coluna] == sujo:
            ambiente[linha][coluna] = limpo

        alvo = sala_suja_mais_proxima(ambiente, linha, coluna)
        if alvo is None:
            break

        alvo_linha, alvo_coluna = alvo
        linha, coluna = proximo_passo_para_alvo(linha, coluna, alvo_linha, alvo_coluna)
        movimentos += 1
        mostrar_passo(ambiente, linha, coluna, agente_b)

    return movimentos


def taxa_eficiencia(ns, t):
    if t == 0:
        return 0
    return ns / t


# Execução
ambiente_inicial = criar_ambiente()
ns_inicial = contar_salas_sujas(ambiente_inicial)

print('Ambiente inicial:')
mostrar_na_tela(ambiente_inicial)
print('Salas sujas iniciais (Ns):', ns_inicial)

ambiente_a = copiar_ambiente(ambiente_inicial)
ambiente_b = copiar_ambiente(ambiente_inicial)

t_a = aspirador_a(ambiente_a)
t_b = aspirador_b(ambiente_b)

te_a = taxa_eficiencia(ns_inicial, t_a)
te_b = taxa_eficiencia(ns_inicial, t_b)

print('--- Resultado Agente A ---')
print('Movimentos (t):', t_a)
print('Taxa de Eficiência (TE):', te_a)
print('Ambiente final do Agente A:')
mostrar_na_tela(ambiente_a)
print('Visual final com os dois agentes (A e B):')
centro_linha, centro_coluna = posicao_inicial_central()
mostrar_com_dois_agentes(ambiente_a, centro_linha, centro_coluna, centro_linha, centro_coluna)

print('--- Resultado Agente B ---')
print('Movimentos (t):', t_b)
print('Taxa de Eficiência (TE):', te_b)
print('Ambiente final do Agente B:')
mostrar_na_tela(ambiente_b)
print('Visual final com os dois agentes (A e B):')
mostrar_com_dois_agentes(ambiente_b, centro_linha, centro_coluna, centro_linha, centro_coluna)

if te_a > te_b:
    print('Agente mais eficiente: A')
elif te_b > te_a:
    print('Agente mais eficiente: B')
else:
    print('Empate de eficiência entre A e B')
