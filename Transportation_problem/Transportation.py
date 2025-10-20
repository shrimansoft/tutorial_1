"""
Transportation Problem - Dijkstra Algorithm

This script demonstrates Dijkstra's algorithm on a weighted graph to find
the shortest path from a source to a destination node.
Refer to L4 slide 28
"""

import numpy as np
from dijkstra import dijkstra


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
