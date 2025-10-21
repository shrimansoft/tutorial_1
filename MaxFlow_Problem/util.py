import networkx as nx
import matplotlib.pyplot as plt


def plot_flow_graph(flow_graph):
    G = nx.from_numpy_array(flow_graph, create_using=nx.DiGraph)
    pos=nx.spring_layout(G,seed=21)

    plt.figure(figsize=(8, 6))

    nx.draw(G, pos, with_labels=True, node_color='lightblue', arrowsize=20)

    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    plt.title("Flow Network Graph")
    plt.show()