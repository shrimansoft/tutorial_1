"""
Dijkstra's Algorithm for finding shortest paths in a weighted graph.
"""

import numpy as np


def dijkstra(graph, start):

    num_nodes = graph.shape[0]

    distances = np.full(num_nodes, np.inf)
    previous_nodes = np.zeros(num_nodes, dtype=int)
    distances[start] = 0 

    paths = [[] for _ in range(num_nodes)] 
    
    unvisited = set(range(num_nodes))
    
    while unvisited:
        # Get the node with the least distance from unvisited nodes
        min_distance, smallest_node = min((distances[i], i) for i in unvisited)
        

        if min_distance == np.inf:
            break
        
        unvisited.remove(smallest_node)  # Remove the node from unvisited

        unvisited_neighbours = [i for i in unvisited if graph[smallest_node, i] != np.inf]

        for neighbor_node in unvisited_neighbours:
                # Calculate distance to neighbor through smallest_node
                calculated_distance = distances[smallest_node] + graph[smallest_node, neighbor_node]
                
                if calculated_distance < distances[neighbor_node]:
                    distances[neighbor_node] = calculated_distance
                    previous_nodes[neighbor_node] = smallest_node
    
    # Reconstruct paths
    for node in range(num_nodes):

        if distances[node] == np.inf:
            paths[node] = []
        else: 
            path = []
            current_node = node

            while current_node != start:
                path.insert(0, current_node)  # Convert to 1-indexed for output
                current_node = previous_nodes[current_node]
        
            # Add the start node
            path.insert(0, start)
            paths[node] = path
    
    return distances, paths
