conceptos = {
    "Inteligencia Artificial": {
        "incluye": ["Aprendizaje Automático", "Procesamiento de Lenguaje Natural", "Visión Computacional"],
    },
    "Aprendizaje Automático": {
        "se divide en": ["Aprendizaje Supervisado", "Aprendizaje No Supervisado", "Aprendizaje por Refuerzo"],
    },
    "Aprendizaje Supervisado": {
        "utiliza técnicas": ["Clasificación", "Regresión"],
    },
    "Aprendizaje No Supervisado": {
        "utiliza técnicas": ["Clustering", "Reducción de Dimensionalidad"],
    },
    "Aprendizaje por Refuerzo": {
        "utiliza algoritmos": ["Q-Learning", "Deep Q Network"],
    },
    "Procesamiento de Lenguaje Natural": {
        "incluye": ["Análisis de Sentimiento", "Traducción Automática"],
    },
    "Visión Computacional": {
        "incluye": ["Reconocimiento de Imágenes", "Detección de Objetos"],
    }
}

def mostrar_relaciones(concepto, red, nivel=0):
    if concepto not in red:
        print(" " * nivel * 4 + f"- {concepto} (sin relaciones definidas)")
        return
    print(" " * nivel * 4 + f"{concepto}:")
    for relacion, conceptos_relacionados in red[concepto].items():
        print(" " * (nivel+1) * 4 + f"{relacion}:")
        for c in conceptos_relacionados:
            mostrar_relaciones(c, red, nivel+2)

import networkx as nx
import matplotlib.pyplot as plt

def crear_grafo(red):
    G = nx.DiGraph()
    for nodo, relaciones in red.items():
        for tipo_relacion, hijos in relaciones.items():
            for hijo in hijos:
                G.add_edge(nodo, hijo, label=tipo_relacion)
    return G

def dibujar_grafo(G):
    pos = nx.spring_layout(G, k=0.5, iterations=50)
    plt.figure(figsize=(12,8))
    nx.draw(G, pos, with_labels=True, node_size=3000, node_color="skyblue", font_size=10, arrows=True)
    edge_labels = nx.get_edge_attributes(G, 'label')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='red')
    plt.title("Red Semántica de Inteligencia Artificial")
    plt.axis('off')
    plt.savefig("red_semantica_ia.png")
    plt.show()

if __name__ == "__main__":
    concepto_usuario = input("Ingrese un concepto clave de IA: ")
    print("\nRelaciones semánticas (texto):")
    mostrar_relaciones(concepto_usuario, conceptos)
    G = crear_grafo(conceptos)
    dibujar_grafo(G)
