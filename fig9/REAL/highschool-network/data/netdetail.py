import numpy as np
import matplotlib.pyplot as plt
import networkx as nx

fig, ax = plt.subplots(1, 2, figsize=(12,5))

filename = 'friendship.adj'
adjmtx = np.loadtxt(filename, dtype=int, delimiter=',')

size = np.shape(adjmtx)[0]
list_degree = adjmtx.sum(axis=1)
avrg_degree = list_degree.mean()
max_degree = list_degree.max()


def get_histogram():
    hist, bin_edges = np.histogram(list_degree, bins=10, density=True)
    ax[0].bar(bin_edges[:-1], hist, width=np.diff(bin_edges), align='edge', edgecolor='black')
    ax[0].set_xlabel(r'$K$')
    ax[0].set_ylabel(r'$Frequency$')
    ax[0].set_title(r'$Degree Distribution$')


def draw_network():
    G = nx.from_numpy_array(adjmtx)
    # pos = nx.spring_layout(G, seed=10)
    # pos = nx.spectral_layout(G)
    pos = nx.kamada_kawai_layout(G)
    random_colors = np.random.rand(size, 3)
    node_sizes = [(s*100)/max_degree for s in list_degree]
    nx.draw(G, 
            pos=pos, 
            ax=ax[1], 
            with_labels=False, 
            node_color=random_colors, 
            edge_color='black', 
            node_size=node_sizes, 
            width=0.5, 
            edgecolors='black', 
            linewidths=1.5, 
            alpha=0.9)
    
    ax[1].set_title('N=%d   K=%.2f'%(size, avrg_degree))

get_histogram()
draw_network()
plt.savefig('friendship.png')
plt.show()