import networkx as nx
import matplotlib.pyplot as plt
import numpy as np


def plot_graph(Cost_matrix):
    G = nx.DiGraph()

    # Add nodes
    for i in range(Cost_matrix.shape[0]):
        G.add_node(i)

    # Add edges only where cost is not infinity
    for i in range(Cost_matrix.shape[0]):
        for j in range(Cost_matrix.shape[1]):
            if Cost_matrix[i, j] != np.inf and Cost_matrix[i, j] != 0:
                G.add_edge(i, j, weight=Cost_matrix[i, j])

    pos = nx.spring_layout(G, seed=21, k=2) 

    plt.figure(figsize=(12, 8)) 

    nx.draw(G, pos, with_labels=True, node_color='lightgreen', 
            node_size=800, arrowsize=20, font_size=12, font_weight='bold')

    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=10)

    plt.title("Transportation Network - Cost Graph")
    plt.show()