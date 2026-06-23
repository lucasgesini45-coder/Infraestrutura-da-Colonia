# SIGIC — Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia

---

## 1. Visão Geral

O SIGIC (Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia) é uma simulação computacional da infraestrutura da colônia espacial **Aurora Siger**, desenvolvida em Python.

O sistema modela a colônia como uma **rede complexa (grafo ponderado)**, permitindo análise de energia, comunicação e eficiência operacional por meio de algoritmos clássicos de teoria dos grafos.

---

## 2. Arquitetura do Sistema

### Estrutura geral da rede

             [Centro de Controle]
                      |
    ---------------------------------------
    |          |            |            |
    [Energia] [Comunicação] [Laboratório] [Habitação]
| | | |
[Oxigênio] [Suporte Médico] [Agricultura]

    
### Modelo computacional

- **Vértices**: módulos da colônia  
- **Arestas**: conexões entre módulos  
- **Pesos**: custo energético, distância ou tempo de comunicação  
- **Estrutura base**: lista de adjacência (JSON)

---

## 3. Tecnologias Utilizadas

- Python 3  
- NumPy (matriz de adjacência)  
- JSON (armazenamento da rede)  
- Heapq (Dijkstra otimizado)  
- Matplotlib (visualização de dados)

---

## 4. Estrutura do Projeto
SIGIC/  
│  
├── codigo_fonte.py  
├── arquivos_auxiliares/  
│ └── dados_colonia.json  
├── rede_colonia.pdf  
├── documentacao_complementar.pdf  
├── link_video.txt  
└── README.md  


---

## 5. Modelagem da Rede (Grafo)

O sistema representa a infraestrutura como um grafo ponderado (direcionado ou não direcionado), onde:

- **G = (V, E)**
- **V** = conjunto de módulos  
- **E** = conexões entre módulos  
- **W** = peso das conexões  

### Representações utilizadas

- Lista de adjacência (principal)
- Matriz de adjacência (NumPy)

---

## 6. Algoritmos Implementados

### 6.1 BFS (Busca em Largura)

Exploração da rede por níveis.

**Aplicações:**
- Verificação de conectividade
- Exploração estrutural

---

### 6.2 DFS (Busca em Profundidade)

Exploração profunda da rede.

**Aplicações:**
- Análise de dependências
- Mapeamento completo da infraestrutura

---

### 6.3 Dijkstra (Caminho mínimo)

Utilizado para encontrar a rota mais eficiente entre módulos.

**Saída:**
- Menor distância
- Caminho ótimo reconstruído

Utiliza fila de prioridade (`heapq`) para otimização.

---

## 7. Análise da Infraestrutura

### 7.1 Módulo crítico

Identifica o nó com maior número de conexões.

### 7.2 Distribuição energética

Ordena módulos por prioridade operacional.

### 7.3 Eficiência do sistema

\[
\text{Eficiência} = \frac{\text{Consumo Total}}{1000} \times 100
\]

---

## 8. Modelagem Matemática

### Crescimento do consumo energético

\[
E(t) = 370 \cdot e^{0.08t}
\]

### Onde:

- **E(t)**: consumo energético ao longo do tempo  
- **t**: tempo (anos)  
- **e**: base do logaritmo natural  

### Interpretação:

O modelo simula crescimento exponencial do consumo energético conforme a expansão da colônia.

---

## 9. Simulação Operacional

O sistema permite simular falhas reais na infraestrutura:

- Falha no laboratório  
- Instabilidade na comunicação  
- Alerta no sistema de oxigênio  

Essas simulações alteram dinamicamente o status dos módulos.

---

## 10. Visualização de Dados

O sistema gera:

- Gráfico de crescimento energético (Matplotlib)
- Matriz de adjacência da rede (NumPy)

---

## 11. Menu Interativo

1 - Consultar módulos
2 - Melhor rota entre módulos (Dijkstra)
3 - Gestão energética
4 - Simulação operacional
5 - Visualização e modelagem
0 - Sair


---

## 12. Funcionalidades Principais

- Leitura de rede via JSON  
- Conversão grafo → matriz de adjacência  
- Cálculo de caminhos mínimos (Dijkstra)  
- Exploração da rede (BFS e DFS)  
- Simulação de falhas  
- Análise de eficiência energética  
- Visualização gráfica  

---

## 13. Execução do Projeto

### Instalação de dependências

```bash
pip install numpy matplotlib
```

## Execuçao
```
python codigo_fonte.py
```
14. Conclusão

O SIGIC demonstra a aplicação prática de:

Grafos e redes complexas
Algoritmos de busca e otimização
Modelagem matemática aplicada
Simulação de sistemas críticos

O projeto simula uma infraestrutura realista de colônia espacial com foco em eficiência, sustentabilidade e governança operacional.

## Integrantes do Projeto

| Nome                                         | RM        |
|----------------------------------------------|-----------|
| Calebe Gonçalves Garcia de Souza            | RM568743  |
| Filipe Souza Nascimento                      | RM573758  |
| Lucas Ribeiro Gesini                         | RM569383  |
| Paulo Henrique Gonçalves Bueno               | RM570456  |
| Raphael de Freitas Silva                     | RM570089  |
