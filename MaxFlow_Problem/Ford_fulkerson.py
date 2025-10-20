"""
Ford-Fulkerson Algorithm for Maximum Flow Problem

This script demonstrates the Ford-Fulkerson algorithm on a flow network.
Refer to Lecture 4 slides pg 4 for the Flow graph
"""

import numpy as np
from FlowGraph import FlowGraph
import networkx as nx
import matplotlib.pyplot as plt



# Define the graph as an adjacency matrix
# Refer Lecture 4 slides pg 4 for the Flow graph
flow_graph = np.array([
    [0, 2, 3, 0, 0, 0],
    [0, 0, 0, 3, 1, 0],
    [0, 0, 0, 1, 1, 0],
    [0, 0, 0, 0, 0, 2],
    [0, 0, 0, 0, 0, 3],
    [0, 0, 0, 0, 0, 0]
], dtype=float)

G = nx.from_numpy_array(flow_graph, create_using=nx.DiGraph)
pos=nx.spring_layout(G,seed=21)

plt.figure(figsize=(8, 6))

nx.draw(G, pos, with_labels=True, node_color='lightblue', arrowsize=20)

edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

plt.title("Flow Network Graph")
plt.show()



# Create a FlowGraph object
g = FlowGraph(flow_graph)



# Set the source and sink
source = 0
sink = 5

# Call the Ford-Fulkerson function and display the result
max_flow = g.FordFulkerson(source, sink)
print(f'The maximum possible flow is {max_flow:.0f}')
