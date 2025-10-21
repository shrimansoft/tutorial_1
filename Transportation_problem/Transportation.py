"""
Transportation Problem - Dijkstra Algorithm

This script demonstrates Dijkstra's algorithm on a weighted graph to find
the shortest path from a source to a destination node.
Refer to L4 slide 28
"""

import numpy as np
from dijkstra import dijkstra
from util import plot_graph

# Define the weighted graph (adjacency matrix)
# L4 slide 28

n = np.inf

Cost_matrix = np.array([
[0,n,2,3,4,n,n,n,n,n,n],
[n,0,3,2,n,4,n,n,n,n,n],
[2,3,0,n,1,2,n,n,n,n,n],
[3,2,n,0,2,n,3,n,n,n,n],
[4,n,1,2,0,n,n,3,4,n,n],
[n,4,2,n,n,0,n,n,2,3,n],
[n,n,n,3,n,n,0,n,n,4,2],
[n,n,n,n,3,n,n,0,n,n,n],
[n,n,n,n,4,2,n,n,0,n,n],
[n,n,n,n,n,3,4,n,n,0,n],
[n,n,n,n,n,n,2,n,n,n,0]
], dtype=float)

# Visualize the graph
plot_graph(Cost_matrix)
# Source and destination nodes
sourcenode = 0
destination_node = 8

# Call the Dijkstra function
total_cost, shortest_paths = dijkstra(Cost_matrix, sourcenode)

# Display the results
print('Shortest path:')
path = shortest_paths[destination_node]
print([int(node) for node in path])  # Convert to regular int for cleaner output

print('\nCost of travel:')
print(f'{total_cost[destination_node]:.1f}')
