import networkx as nx
import matplotlib.pyplot as plt


# ============================================================
# B1 - VULNERABILIDADE EM REDE DE COMPUTADORES
# ============================================================

print("=" * 65)
print("          B1 - VULNERABILIDADE EM REDE DE COMPUTADORES")
print("=" * 65)


# ============================================================
# 1. DEFINIÇÃO DOS VÉRTICES
# ============================================================

vertices = [
    "R1", "R2", "R3", "R4", "R5", "R6", "R7",
    "R8", "R9", "R10", "R11", "R12", "R13"
]


# ============================================================
# 2. DEFINIÇÃO DAS ARESTAS
# ============================================================

arestas = [
    ("R1", "R2"),
    ("R1", "R3"),
    ("R2", "R4"),
    ("R3", "R4"),
    ("R3", "R5"),
    ("R5", "R6"),
    ("R5", "R7"),
    ("R6", "R7"),
    ("R7", "R8"),
    ("R8", "R9"),
    ("R8", "R10"),
    ("R9", "R10"),
    ("R10", "R11"),
    ("R11", "R12"),
    ("R11", "R13"),
    ("R12", "R13")
]


# ============================================================
# 3. CRIAÇÃO DO GRAFO
# ============================================================

G = nx.Graph()

G.add_nodes_from(vertices)
G.add_edges_from(arestas)


# ============================================================
# 4. INFORMAÇÕES DA REDE
# ============================================================

print("\nINFORMAÇÕES DA REDE")
print("-" * 65)

print(f"Número de dispositivos (vértices): {len(vertices)}")
print(f"Número de conexões (arestas): {len(arestas)}")


# ============================================================
# 5. COMPONENTES CONEXAS DA REDE ORIGINAL
# ============================================================

componentes_originais = list(nx.connected_components(G))

print("\nCOMPONENTES DA REDE ORIGINAL")
print("-" * 65)

print(f"Número de componentes conexas: {len(componentes_originais)}")

for i, componente in enumerate(componentes_originais, 1):
    componente_ordenado = sorted(
        componente,
        key=lambda x: int(x[1:])
    )

    print(f"Componente {i}: {componente_ordenado}")


# ============================================================
# 6. IDENTIFICAÇÃO DOS PONTOS DE CORTE
# ============================================================

pontos_de_corte = list(nx.articulation_points(G))

# Ordena R1, R2, R3... R10, R11...
pontos_de_corte.sort(
    key=lambda x: int(x[1:])
)


print("\nPONTOS DE CORTE")
print("-" * 65)

print("Dispositivos identificados:")

for vertice in pontos_de_corte:
    print(f"  - {vertice}")

print(f"\nQuantidade de pontos de corte: {len(pontos_de_corte)}")


# ============================================================
# 7. ANÁLISE INDIVIDUAL DE CADA PONTO DE CORTE
# ============================================================

print("\n")
print("=" * 65)
print("                    ANÁLISE DAS FALHAS")
print("=" * 65)


for vertice in pontos_de_corte:

    print(f"\n>>> FALHA DO DISPOSITIVO {vertice}")
    print("-" * 65)

    # Número de componentes antes da falha
    componentes_antes = list(nx.connected_components(G))

    # Cria uma cópia do grafo
    G_falha = G.copy()

    # Remove o dispositivo
    G_falha.remove_node(vertice)

    # Componentes depois da falha
    componentes_depois = list(nx.connected_components(G_falha))

    print(
        f"Componentes antes da falha: "
        f"{len(componentes_antes)}"
    )

    print(
        f"Componentes após a falha: "
        f"{len(componentes_depois)}"
    )

    print("\nPartes da rede após a remoção:")

    for i, componente in enumerate(componentes_depois, 1):

        componente_ordenado = sorted(
            componente,
            key=lambda x: int(x[1:])
        )

        print(
            f"    Componente {i}: "
            f"{componente_ordenado}"
        )


# ============================================================
# 8. RESUMO FINAL
# ============================================================

print("\n")
print("=" * 65)
print("                         RESUMO FINAL")
print("=" * 65)

print(
    f"\nA rede possui {len(vertices)} dispositivos "
    f"e {len(arestas)} conexões."
)

print(
    f"A rede originalmente possui "
    f"{len(componentes_originais)} componente conexa."
)

print("\nPontos de corte encontrados:")

for vertice in pontos_de_corte:
    print(f"  - {vertice}")

print(
    f"\nTotal: {len(pontos_de_corte)} pontos de corte."
)


# ============================================================
# 9. INTERPRETAÇÃO NO CONTEXTO DA REDE
# ============================================================

print("\nINTERPRETAÇÃO")
print("-" * 65)

print(
    "Os pontos de corte representam dispositivos cuja falha "
    "pode dividir a rede em partes desconectadas."
)

print(
    "Quando um desses dispositivos deixa de funcionar, "
    "a comunicação entre diferentes partes da infraestrutura "
    "pode ser interrompida."
)

print(
    "Portanto, os dispositivos identificados devem receber "
    "atenção especial em estratégias de redundância e segurança."
)


# ============================================================
# 10. REPRESENTAÇÃO VISUAL DO GRAFO
# ============================================================

# Posições dos dispositivos
pos = {
    "R1": (0, 6),
    "R2": (0, 5),
    "R3": (2, 5),
    "R4": (2, 4),

    "R5": (4, 4),
    "R6": (4, 3),
    "R7": (6, 3),

    "R8": (8, 3),
    "R9": (8, 2),
    "R10": (10, 2),

    "R11": (10, 0),
    "R12": (8, -1),
    "R13": (12, -1)
}


# ============================================================
# 11. DEFINIÇÃO DAS CORES
# ============================================================

# Vermelho = ponto de corte
# Azul = dispositivo normal

cores = []

for vertice in G.nodes():

    if vertice in pontos_de_corte:
        cores.append("red")
    else:
        cores.append("skyblue")


# ============================================================
# 12. CRIAÇÃO DA FIGURA
# ============================================================

plt.figure(figsize=(14, 8))

plt.title(
    "B1 - Rede de Computadores e Pontos de Corte",
    fontsize=20,
    fontweight="bold"
)


# Desenha as arestas
nx.draw_networkx_edges(
    G,
    pos,
    width=2,
    edge_color="black"
)


# Desenha os vértices
nx.draw_networkx_nodes(
    G,
    pos,
    node_color=cores,
    node_size=1400,
    edgecolors="black",
    linewidths=1.5
)


# Desenha os nomes dos dispositivos
nx.draw_networkx_labels(
    G,
    pos,
    font_size=12,
    font_weight="bold"
)


# ============================================================
# 13. LEGENDA
# ============================================================

plt.scatter(
    [],
    [],
    s=300,
    c="red",
    edgecolors="black",
    label="Ponto de corte"
)

plt.scatter(
    [],
    [],
    s=300,
    c="skyblue",
    edgecolors="black",
    label="Dispositivo comum"
)

plt.legend(
    loc="upper right",
    fontsize=11
)


# Remove os eixos
plt.axis("off")


# Ajusta automaticamente o espaço
plt.tight_layout()


# ============================================================
# 14. SALVA A IMAGEM
# ============================================================

plt.savefig(
    "grafo_B1.png",
    dpi=300,
    bbox_inches="tight"
)


# ============================================================
# 15. MOSTRA A IMAGEM
# ============================================================

plt.show()


print("\n")
print("=" * 65)
print("Imagem salva como: grafo_B1.png")
print("Análise concluída.")
print("=" * 65)
