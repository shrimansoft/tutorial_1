import numpy as np
from collections import deque


class FlowGraph:
    """
    A class to represent a flow network graph and implement Ford-Fulkerson algorithm.
    """
    
    def __init__(self, graph):
        """
        Initialize the flow graph.
        
        Parameters:
        -----------
        graph : numpy.ndarray or list
            Adjacency matrix representing the residual graph
        """
        self.graph = np.array(graph, dtype=float)
        self.rows = self.graph.shape[0]
    
    def BFS(self, s, t):
        """
        Perform BFS to check for a path from source to sink.
        
        Parameters:
        -----------
        s : int
            Source node
        t : int
            Sink node
            
        Returns:
        --------
        found : bool
            True if path exists, False otherwise
        parent : numpy.ndarray
            Array storing parent node for each node in the path
        """
        # To store the path, by storing parent node for each node
        parent = np.full(self.rows, -1, dtype=int)
        # Initialize all nodes as unvisited
        visited = np.zeros(self.rows, dtype=bool)
        
        # Create a queue for BFS
        queue = deque()
        queue.append(s)  # Add the source node
        visited[s] = True  # Initialize the source node as visited
        
        # BFS Loop
        while queue:
            u = queue.popleft()  # Dequeue front element
            
            # Loop through all vertices connected to u
            for ind in range(self.rows):
                # Condition for finding a feasible path: node not visited and edge has capacity
                if not visited[ind] and self.graph[u, ind] > 0:
                    queue.append(ind)  # Enqueue the node
                    visited[ind] = True  # Mark it visited
                    parent[ind] = u  # Keep track of the parent nodes
                    
                    # If we reach the sink, return true
                    if ind == t:
                        return True, parent
        
        # If BFS is complete without finding sink, return false
        return False, parent
    
    def FordFulkerson(self, source, sink):
        """
        Ford-Fulkerson algorithm to calculate maximum flow.
        
        Parameters:
        -----------
        source : int
            Source node
        sink : int
            Sink node
            
        Returns:
        --------
        max_flow : float
            Maximum flow from source to sink
        """
        # To store augmenting path
        parent = np.full(self.rows, -1, dtype=int)
        max_flow = 0  # Initialize flow to 0
        
        # Augment the flow while there is a path from source to sink
        while True:
            found, parent = self.BFS(source, sink)
            if not found:
                break  # No more augmenting path, exit loop
            
            # Find the maximum flow through the path found by BFS
            path_flow = float('inf')
            s = sink
            while s != source:
                path_flow = min(path_flow, self.graph[parent[s], s])
                s = parent[s]
            
            # Update residual capacities of the edges and reverse edges
            v = sink
            while v != source:
                u = parent[v]
                self.graph[u, v] -= path_flow
                # Update reverse edge as well
                self.graph[v, u] += path_flow
                v = parent[v]  # Update for checking next flow edge
            
            # Add path flow to the overall flow
            max_flow += path_flow
        
        return max_flow
