import time
import networkx as nx
import matplotlib.pyplot as plt
import itertools
import matplotlib.image as mpimg
import heapq
from matplotlib.animation import FuncAnimation

Lista_ciudades = [33, 13, 15, 31, 0, 76]  # A=33, B=13, C=15, D=31, E=0, F=76

#Grafo dirigido
grafo = nx.DiGraph()
grafo.add_nodes_from(Lista_ciudades)

#Direcciones A (33)
grafo.add_edge(33, 13, peso=3)
grafo.add_edge(33, 15, peso=4)
grafo.add_edge(33, 31, peso=9)
grafo.add_edge(33, 0, peso=8)
grafo.add_edge(33, 76, peso=5)
#Direcciones B (13)
grafo.add_edge(13, 33, peso=3)
grafo.add_edge(13, 15, peso=7)
grafo.add_edge(13, 31, peso=9)
grafo.add_edge(13, 0, peso=2)
grafo.add_edge(13, 76, peso=3)
#Direcciones C (15)
grafo.add_edge(15, 33, peso=4)
grafo.add_edge(15, 13, peso=7)
grafo.add_edge(15, 31, peso=5)
grafo.add_edge(15, 0, peso=10)
grafo.add_edge(15, 76, peso=4)
#Direcciones D (31)
grafo.add_edge(31, 33, peso=9)
grafo.add_edge(31, 13, peso=9)
grafo.add_edge(31, 15, peso=5)
grafo.add_edge(31, 0, peso=1)
grafo.add_edge(31, 76, peso=5)
#Direcciones E (0)
grafo.add_edge(0, 33, peso=8)
grafo.add_edge(0, 13, peso=2)
grafo.add_edge(0, 15, peso=10)
grafo.add_edge(0, 31, peso=1)
grafo.add_edge(0, 76, peso=4)
#Direcciones F (76)
grafo.add_edge(76, 33, peso=5)
grafo.add_edge(76, 13, peso=3)
grafo.add_edge(76, 15, peso=4)
grafo.add_edge(76, 31, peso=5)
grafo.add_edge(76, 0, peso=4)

def reconstruir_camino(predecesores, origen, destino):
    """Reconstruye el camino más corto desde el destino hacia atrás"""
    camino = []
    nodo = destino
    while nodo is not None:
        camino.insert(0, nodo)
        nodo = predecesores[nodo]
    if camino[0] == origen:
        return camino
    else:
        return []

def Dijkstra(grafo, nodo_origen, peso_attr='peso'):
    """Implementa el algoritmo de Dijkstra para encontrar caminos más cortos"""
    distancias = {n: float('inf') for n in grafo.nodes()}
    predecesores = {n: None for n in grafo.nodes()}
    distancias[nodo_origen] = 0
    cola = [(0, nodo_origen)]

    while cola:
        distancia_actual, nodo_actual = heapq.heappop(cola)
        if distancia_actual > distancias[nodo_actual]:
            continue

        for vecino in grafo.neighbors(nodo_actual):
            peso = grafo[nodo_actual][vecino].get(peso_attr, 1)
            nueva_distancia = distancias[nodo_actual] + peso

            if nueva_distancia < distancias[vecino]:
                distancias[vecino] = nueva_distancia
                predecesores[vecino] = nodo_actual
                heapq.heappush(cola, (nueva_distancia, vecino))
    
    return distancias, predecesores

def execution(destino):
    #Posicionar adecuadamente los vertices
    posiciones = nx.spring_layout(grafo, seed=10)
    pesos = nx.get_edge_attributes(grafo, "peso")
    
    origen = 33  
    
    # Ejecutar Dijkstra

    distancias, predecesores = Dijkstra(grafo, origen)
    camino = reconstruir_camino(predecesores, origen, destino)
    
    if not camino:
        return
    
    # Identificar aristas del camino
    aristas_camino = [(camino[i], camino[i+1]) for i in range(len(camino)-1)]
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    def actualizar(frame):
        ax.clear()
        
        # Cargar imagen de fondo
        try:
            img = mpimg.imread("C:/Users/juand/OneDrive/Escritorio/PIP-manager/PIP_manager/static/images/pip_boy_wallpaper.png")
            ax.imshow(img, extent=[-1.1, 1.1, -1.1, 1.1], aspect='auto')
        except:
            ax.set_facecolor('#0a0a0a')
        
        # Alternar color: verde si frame es par, rojo si es impar
        color_camino = "#00ff00" if frame % 2 == 0 else "red"
        
        colores_aristas = []
        anchos_aristas = []
        for arista in grafo.edges():
            if arista in aristas_camino:
                colores_aristas.append(color_camino)
                anchos_aristas.append(3)  # Más grueso para el camino
            else:
                colores_aristas.append("#00ff00")
                anchos_aristas.append(1)
        
        nx.draw(
            grafo, posiciones, with_labels=True,
            node_color="#00aa00", edge_color=colores_aristas,
            font_color="black", font_weight="bold", 
            node_size=1500, ax=ax, arrows=True, 
            arrowsize=20, width=anchos_aristas
        )
        
        nx.draw_networkx_edge_labels(
            grafo, posiciones, edge_labels=pesos,
            font_color="#00ff00", font_size=6,
            bbox=dict(facecolor="darkgreen", edgecolor="none", alpha=0.7),
            ax=ax
        )
        
        ax.set_title(f"Camino óptimo del refugio {origen} al refugio {destino}, Distancia: {distancias[destino]}", 
                     fontsize=12, fontweight="bold", color="green")
        fig.patch.set_facecolor('#0a0a0a')
        plt.axis("off")
    
    # Crear animación que alterna entre verde y rojo cada 500ms
    anim = FuncAnimation(fig, actualizar, frames=20, interval=500, repeat=True)
    plt.show()

execution(15)