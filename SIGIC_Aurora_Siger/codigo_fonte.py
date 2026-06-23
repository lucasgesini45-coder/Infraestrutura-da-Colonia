import heapq
import numpy as np
import json
import matplotlib.pyplot as plt
 
# =====================================================
# CARREGAMENTO DO JSON
# =====================================================
    #Leitura Do Arquivo Json
with open("arquivos_auxiliares/dados_colonia.json", "r", encoding="utf-8") as f:
    dados = json.load(f)

modulos = dados["modulos"]
grafo = dados["grafo"]

# =====================================================
# 3. MATRIZ DE ADJACÊNCIA
# =====================================================
    # Converte o grafo em matriz de adjacência para análise numérica
vertices = list(grafo.keys())
matriz = np.zeros((len(vertices), len(vertices)))

for i, origem in enumerate(vertices):
    for destino, peso in grafo[origem].items():
        j = vertices.index(destino)
        matriz[i][j] = peso

# =====================================================
# 4. BFS
# =====================================================
    # BFS: percorre o grafo por níveis a partir de um nó inicial
def bfs(grafo, inicio):
    visitados = []
    fila = [inicio]

    while fila:
        v = fila.pop(0)
        if v not in visitados:
            visitados.append(v)
            fila.extend(grafo[v])
    return visitados

# =====================================================
# 5. DFS
# =====================================================
    # DFS: percorre o grafo explorando profundidade antes de retornar
def dfs(grafo, inicio, visitados=None):
    if visitados is None:
        visitados = []

    visitados.append(inicio)

    for vizinho in grafo[inicio]:
        if vizinho not in visitados:
            dfs(grafo, vizinho, visitados)

    return visitados

# =====================================================
# 6. DIJKSTRA COM CAMINHO (IMPORTANTE)
# =====================================================
    # Algoritmo de Dijkstra para encontrar o menor caminho entre módulos
def dijkstra(grafo, origem):

    dist = {v: float("inf") for v in grafo}
    anterior = {v: None for v in grafo}

    dist[origem] = 0
    fila = [(0, origem)]

    while fila:

        atual_dist, atual = heapq.heappop(fila)

        for vizinho, peso in grafo[atual].items():

            nova_dist = atual_dist + peso

            if nova_dist < dist[vizinho]:
                dist[vizinho] = nova_dist
                anterior[vizinho] = atual
                heapq.heappush(fila, (nova_dist, vizinho))

    return dist, anterior


def reconstruir_caminho(anterior, destino):             # Reconstrói o caminho mínimo a partir do resultado do Dijkstra
    caminho = []
    atual = destino

    while atual is not None:
        caminho.append(atual)
        atual = anterior[atual]

    return caminho[::-1]

# =====================================================
# 7. MÓDULO CRÍTICO
# =====================================================
    # Identifica o módulo mais conectado da rede (ponto crítico)
def modulo_critico():
    graus = {m: len(grafo[m]) for m in grafo}
    critico = max(graus, key=graus.get)

    print("\nMÓDULO CRÍTICO:", critico)

# =====================================================
# 8. DISTRIBUIÇÃO ENERGÉTICA
# =====================================================
    # Ordena módulos por prioridade para distribuição de energia
def distribuicao_energia():
    ranking = sorted(modulos.items(), key=lambda x: x[1]["prioridade"], reverse=True)

    print("\nPRIORIDADE DE ENERGIA:")
    for m, d in ranking:
        print(m, "->", d["prioridade"])

# =====================================================
# 9. MODELO MATEMÁTICO
# =====================================================
    # Modela crescimento do consumo energético ao longo do tempo
def consumo_futuro(t):
    return 370 * np.exp(0.08 * t)

anos = np.arange(0, 10)
consumos = [consumo_futuro(t) for t in anos]

# =====================================================
# 10. EFICIÊNCIA
# =====================================================

def eficiencia():
    total = sum(m["consumo"] for m in modulos.values())
    print(f"\nEficiência: {(total/1000)*100:.2f}%")

# =====================================================
# 11. ESG
# =====================================================
    # Exibe diretrizes ambientais, sociais e de sustentabilidade (ESG)
def esg():
    print("\nESG:")
    print("- Agricultura sustentável")
    print("- Oxigênio renovável")
    print("- Redução de desperdício energético")

# =====================================================
# 12. SIMULAÇÃO
# =====================================================

def simulacao():
    print("\nSIMULAÇÃO OPERACIONAL")
    print("1 - Falha no Laboratório")
    print("2 - Produção de Oxigênio em alerta")
    print("3 - Comunicação instável")

    opc = input("Escolha: ")

    if opc == "1":
        modulos["Laboratorio"]["status"] = "Manutenção"
        print("Laboratório em manutenção")

    elif opc == "2":
        modulos["ProducaoOxigenio"]["status"] = "Alerta"
        print("Oxigênio em alerta")

    elif opc == "3":
        modulos["Comunicacao"]["status"] = "Instável"
        print("Comunicação instável")

# =====================================================
# 13. PAINEL
# =====================================================
# Menu principal do sistema SIGIC com opções de operação
while True:

    print("\n==============================")
    print("SIGIC - AURORA SIGER")
    print("==============================")

    print("1 - Consultar módulos")              # Exibe informações de todos os módulos
    print("2 - Melhor rota entre módulos")      # Calcula menor caminho entre dois módulos usando Dijkstra
    print("3 - Gestão energética")              # Executa análise de energia e eficiência da colônia
    print("4 - Simulação operacional")          # Executa simulações operacionais de falhas
    print("5 - Visualização e modelagem")       # Gera gráfico e exibe matriz de adjacência
    print("0 - Sair")                           #Encerra o Programa

    op = input("\nEscolha: ")

    # ------------------------------
    # 1 - MÓDULOS
    # ------------------------------
    if op == "1":
        for m, d in modulos.items():
            print("\n", m)
            for k, v in d.items():
                print(k, ":", v)

    # ------------------------------
    # 2 - DIJKSTRA COM DESTINO
    # ------------------------------
    elif op == "2":
        print("\n Escolha o modulo de Origem e o Modulo de Destino para calcular a menor rota entre eles.")
        origem = input("Origem: ")
        destino = input("Destino: ")

        dist, ant = dijkstra(grafo, origem)

        caminho = reconstruir_caminho(ant, destino)

        print("\nMenor caminho:")
        print(" -> ".join(caminho))
        print("Distância:", dist[destino])

    # ------------------------------
    # 3 - ENERGIA
    # ------------------------------
    elif op == "3":
        modulo_critico()
        distribuicao_energia()
        eficiencia()

    # ------------------------------
    # 4 - SIMULAÇÃO
    # ------------------------------
    elif op == "4":
        simulacao()

    # ------------------------------
    # 5 - GRÁFICOS
    # ------------------------------
    elif op == "5":

        plt.figure()
        plt.plot(anos, consumos, marker="o")
        plt.title("Crescimento Energético")
        plt.xlabel("Tempo")
        plt.ylabel("Consumo")
        plt.grid()
        plt.show()

        print("\nMatriz de adjacência:\n")
        print(matriz)

    # ------------------------------
    # SAIR
    # ------------------------------
    elif op == "0":
        break

    else:
        print("Opção i1nválida")