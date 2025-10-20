"""
Transportation Problem - Dijkstra Algorithm

This script demonstrates Dijkstra's algorithm on a weighted graph to find
the shortest path from a source to a destination node.
Refer to L4 slide 28
"""

import numpy as np
from dijkstra import dijkstra
import networkx as nx
import matplotlib.pyplot as plt




# Define the weighted graph (adjacency matrix)
# L4 slide 28
Cost_matrix = np.array([
    [0,      np.inf, 2,      3,      4,      np.inf, np.inf, np.inf, np.inf, np.inf, np.inf],
    [np.inf, 0,      3,      2,      np.inf, 4,      np.inf, np.inf, np.inf, np.inf, np.inf],
    [2,      3,      0,      np.inf, 1,      2,      np.inf, np.inf, np.inf, np.inf, np.inf],
    [3,      2,      np.inf, 0,      2,      np.inf, 3,      np.inf, np.inf, np.inf, np.inf],
    [4,      np.inf, 1,      2,      0,      np.inf, np.inf, 3,      4,      np.inf, np.inf],
    [np.inf, 4,      2,      np.inf, np.inf, 0,      np.inf, np.inf, 2,      3,      np.inf],
    [np.inf, np.inf, np.inf, 3,      np.inf, np.inf, 0,      np.inf, np.inf, 4,      2],
    [np.inf, np.inf, np.inf, np.inf, 3,      np.inf, np.inf, 0,      np.inf, np.inf, np.inf],
    [np.inf, np.inf, np.inf, np.inf, 4,      2,      np.inf, np.inf, 0,      np.inf, np.inf],
    [np.inf, np.inf, np.inf, np.inf, np.inf, 3,      4,      np.inf, np.inf, 0,      np.inf],
    [np.inf, np.inf, np.inf, np.inf, np.inf, np.inf, 2,      np.inf, np.inf, np.inf, 0]
], dtype=float)

# Create graph excluding infinite weights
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

# Source and destination nodes
sourcenode = 1
destination_node = 11

# Call the Dijkstra function
total_cost, shortest_paths = dijkstra(Cost_matrix, sourcenode)

# Display the results
print('Shortest path:')
path = shortest_paths[destination_node - 1]
print([int(node) for node in path])  # Convert to regular int for cleaner output

print('\nCost of travel:')
print(f'{total_cost[destination_node - 1]:.1f}')
