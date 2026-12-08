import networkx as nx            
import matplotlib.pyplot as plt 

grafo = {
    "Ana":    ["Bruno", "Carla"],
    "Bruno":  ["Ana", "Daniel"],
    "Carla":  ["Ana", "Daniel", "Eva"],
    "Daniel": ["Bruno", "Carla"],
    "Eva":    ["Carla"],
}
def adicionar_amizade(a, b):
    grafo.setdefault(a, [])       
    grafo.setdefault(b, [])
    if b not in grafo[a]:         
        grafo[a].append(b)
    if a not in grafo[b]:
        grafo[b].append(a)
    print(f">> Amizade entre {a} e {b} adicionada!")

def mostrar_grafo():
    G = nx.Graph()                        
    for pessoa, amigos in grafo.items():
        G.add_node(pessoa)                
        for amigo in amigos:
            G.add_edge(pessoa, amigo)     
    nx.draw(G, with_labels=True, node_color="#8ecae6",
            node_size=1500, font_size=10, font_weight="bold")
    plt.title("Rede de amizades")
    plt.show()                           

def busca_largura(inicio):
    visitados = []                
    fila = [inicio]              
    while fila:                  
        atual = fila.pop(0)       
        if atual not in visitados:
            visitados.append(atual)
            for vizinho in grafo[atual]:      
                if vizinho not in visitados:
                    fila.append(vizinho)      
    return visitados

def ver_conexoes(pessoa):
    if pessoa not in grafo:
        print(">> Essa pessoa nao esta no grafo.")
        return
    print(f"\n{pessoa} esta ligado(a) diretamente a: {grafo[pessoa]}")
    alcancaveis = busca_largura(pessoa)
    alcancaveis.remove(pessoa)  
    print(f"Rede alcancavel (BFS) a partir de {pessoa}: {alcancaveis}")

def main():
    while True:
        print("\n===== REDE SOCIAL (GRAFO) =====")
        print("1 - Adicionar amizade")
        print("2 - Mostrar o grafo (desenho)")
        print("3 - Ver conexoes de uma pessoa")
        print("4 - Sair")
        opcao = input("Escolha uma opcao: ")

        if opcao == "1":
            a = input("Nome da pessoa 1: ").strip()
            b = input("Nome da pessoa 2: ").strip()
            adicionar_amizade(a, b)      
        elif opcao == "2":
            mostrar_grafo()
        elif opcao == "3":
            pessoa = input("Digite o nome da pessoa: ").strip()
            ver_conexoes(pessoa)
        elif opcao == "4":
            print("Encerrando o programa. Ate mais!")
            break
        else:
            print(">> Opcao invalida.")
            
if __name__ == "__main__":
    main()
