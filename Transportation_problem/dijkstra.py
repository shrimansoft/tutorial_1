"""
Dijkstra's Algorithm for finding shortest paths in a weighted graph.
"""

import numpy as np


def dijkstra(graph, start):
    """
    Dijkstra's algorithm to find shortest paths from a start node to all other nodes.
    
    Parameters:
    -----------
    graph : numpy.ndarray
        Adjacency matrix representing the weighted graph
    start : int
        Starting node (1-indexed, will be converted to 0-indexed internally)
        
    Returns:
    --------
    distances : numpy.ndarray
        Shortest distances from start node to all other nodes
    paths : list
        List of paths from start node to each node
    """
    num_nodes = graph.shape[0]
    distances = np.full(num_nodes, np.inf)
    distances[start - 1] = 0  # Convert to 0-indexed
    previous_nodes = np.zeros(num_nodes, dtype=int)  # Parent nodes initialization
    paths = [[] for _ in range(num_nodes)]  # Paths from start to each node
    
    unvisited = set(range(num_nodes))  # Set of unvisited nodes
    
    while unvisited:
        # Get the node with the least distance from unvisited nodes
        unvisited_distances = [(distances[i], i) for i in unvisited]
        min_distance, smallest_node = min(unvisited_distances)
        
        # If the smallest distance is infinity, remaining nodes are unreachable
        if min_distance == np.inf:
            break
        
        unvisited.remove(smallest_node)  # Remove the node from unvisited
        
        # Check all neighbors of the current node
        for neighbor_node in range(num_nodes):
            if neighbor_node in unvisited:
                # Calculate distance to neighbor through smallest_node
                edge_weight = graph[smallest_node, neighbor_node]
                
                if edge_weight != np.inf:  # If there's an edge
                    calculated_distance = distances[smallest_node] + edge_weight
                    
                    # Update if calculated distance is less than current distance
                    if calculated_distance < distances[neighbor_node]:
                        distances[neighbor_node] = calculated_distance
                        previous_nodes[neighbor_node] = smallest_node
    
    # Reconstruct paths
    for node in range(num_nodes):
        path = []
        current_node = node
        
        # Check if node is reachable
        if distances[node] == np.inf:
            paths[node] = []
            continue
        
        # Backtrack from destination to source
        while current_node != start - 1:
            path.insert(0, current_node + 1)  # Convert to 1-indexed for output
            current_node = previous_nodes[current_node]
        
        # Add the start node
        path.insert(0, start)
        paths[node] = path
    
    return distances, paths
