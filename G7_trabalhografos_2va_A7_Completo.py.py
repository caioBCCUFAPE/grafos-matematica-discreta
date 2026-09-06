import matplotlib.pyplot as plt
import networkx as nx


class Grafo:
    def __init__(self):
        self.lista_adjacencia = {}
        self.G = nx.Graph()

    def construir_A7(self, origem, destino):
        if origem not in self.lista_adjacencia:
            self.lista_adjacencia[origem] = []

        if destino not in self.lista_adjacencia:
            self.lista_adjacencia[destino] = []

        self.lista_adjacencia[origem].append(destino)
        self.lista_adjacencia[destino].append(origem)

        self.G.add_edge(origem, destino)

    def contruir_b1(self, origem, destino):
        if origem not in self.lista_adjacencia:
            self.lista_adjacencia[origem] = []

        if destino not in self.lista_adjacencia:
            self.lista_adjacencia[destino] = []

        self.lista_adjacencia[origem].append(destino)
        self.lista_adjacencia[destino].append(origem)
        self.G.add_edge(origem, destino)


def colorir_grafo_backtracking(grafo_nx):
    """
    Determina o numero cromatico de um grafo e uma coloracao propria
    valida, usando busca com backtracking
    """
    vertices = list(grafo_nx.nodes())

    def tentar_colorir(k):
        coloracao = {}

        def backtrack(indice):

            if indice == len(vertices):
                return True

            v = vertices[indice]

            cores_vizinhas = {
                coloracao[viz] for viz in grafo_nx.neighbors(v) if viz in coloracao
            }

            for cor in range(k):
                if cor not in cores_vizinhas:
                    coloracao[v] = cor
                    if backtrack(indice + 1):
                        return True
                    del coloracao[v] 

            return False  

        if backtrack(0):
            return coloracao
        return None

    k = 1
    while True:
        resultado = tentar_colorir(k)
        if resultado is not None:
            return k, resultado
        k += 1


def montar_A7():
    grafo_a7 = Grafo()
    arestas_a7 = [
        (1, 2), (1, 3), (2, 4), (3, 4), (3, 5), (4, 6), (5, 6), (5, 7),
        (6, 8), (7, 8), (7, 9), (8, 10), (9, 10), (9, 11), (10, 12), (11, 12)
    ]
    for origem, destino in arestas_a7:
        grafo_a7.construir_A7(origem, destino)

    numero_cromatico, coloracao = colorir_grafo_backtracking(grafo_a7.G)

    print(f"\nNumero cromatico do grafo: {numero_cromatico}")

    blocos = {}
    for vertice, cor in coloracao.items():
        blocos.setdefault(cor, []).append(vertice)

    for cor, docentes in sorted(blocos.items()):
        nomes = [f"D{v}" for v in sorted(docentes)]
        print(f"Periodo {cor + 1}: {', '.join(nomes)}")

    paleta = ['skyblue', 'salmon', 'lightgreen', 'khaki', 'plum', 'lightgray']
    cores_dos_nos = [paleta[coloracao[v] % len(paleta)] for v in grafo_a7.G.nodes()]

    plt.figure("Grafo A7 completo", figsize=(8, 6))

    pos = nx.spring_layout(grafo_a7.G, seed=42)

    nx.draw(grafo_a7.G,
            pos,
            with_labels=True,
            node_color=cores_dos_nos,
            edge_color='black',
            node_size=600,
            font_size=12,
            font_weight='bold')

    plt.title(f"Grafo A7 - coloracao propria (X(G) = {numero_cromatico})")
    plt.show()

    return grafo_a7, numero_cromatico, coloracao


def montar_b1():
    grafo_b1 = Grafo()
    arestas_b1 = [
        (1, 2), (1, 3), (2, 4), (3, 4), (3, 5), (5, 6), (5, 7), (6, 7),
        (7, 8), (8, 9), (8, 10), (9, 10), (10, 11), (11, 12), (11, 13), (12, 13)
    ]

    for origem, destino in arestas_b1:
        grafo_b1.contruir_b1(origem, destino)

    plt.figure("Grafo B1 completo", figsize=(8, 6))

    pos = nx.spring_layout(grafo_b1.G, seed=42)

    nx.draw(grafo_b1.G,
            pos,
            with_labels=True,
            node_color='skyblue',
            edge_color='black',
            node_size=600,
            font_size=12,
            font_weight='bold')

    plt.title("Vizualização do grafo b1: ")
    plt.show()

    return grafo_b1


def main():

    while True:
        print("Selecione o numero da opção que deseja executar: \n")
        print("1 - contruir A7 \n")
        print("2 - construir B1 \n")
        print("3 - sair")
        try:
            opcao = int(input())
        except ValueError:
            print("Entrada inválida! Por favor, digite um número.")
            continue

        if opcao not in [1, 2, 3]:
            print("opção invalida!!")

        elif opcao == 1:
            montar_A7()

        elif opcao == 2:
            montar_b1()

        elif opcao == 3:
            print("Ate a proxima :)")
            break


if __name__ == "__main__":
    main()