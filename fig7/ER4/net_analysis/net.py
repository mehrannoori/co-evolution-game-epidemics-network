import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx

# file = 'net.network'; N = 3
# file = 'dublin.adj'; N = 410
# file = 'ER10000.csv'; N = 10000
file = 'ER4.network.csv'; N = 10000

A = pd.read_csv(file, dtype=int, header=None, usecols=range(0, N))
A = A.to_numpy(dtype=int, copy=True)

size = A.shape[0]
list_degree = A.sum(axis=1)
avrg_degree = list_degree.mean()
max_degree = list_degree.max()
min_degree = list_degree.min()

def get_histogram():
    fig, ax = plt.subplots(1, 1, figsize=(9,5))
    hist, bin_edges = np.histogram(list_degree, bins=13, density=True)
    ax.bar(bin_edges[:-1], hist, width=np.diff(bin_edges), align='edge', edgecolor='black')
    ax.set_xlabel(r'$K$')
    ax.set_ylabel(r'$Frequency$')
    ax.set_title(f'Size: {size} | min: {min_degree} | max: {max_degree}')
    plt.savefig(file+'.png', dpi=300)
    plt.show()
    # ax.set_xlim([20, 100])


def draw_network():
    fig, ax = plt.subplots(1, 1, figsize=(9,5))
    G = nx.from_numpy_array(A)
    # pos = nx.spring_layout(G, seed=10)
    # pos = nx.spectral_layout(G)
    # pos = nx.kamada_kawai_layout(G)
    # random_colors = np.random.rand(size, 3)
    # node_sizes = [(s*100)/max_degree for s in list_degree]
    nx.draw(G, ax=ax, node_size=1)
    plt.savefig(file+'graph.png', dpi=300)
    plt.show()
    
    # ax[1].set_title('N=%d   K=%.2f'%(size, avrg_degree))



# get_histogram()
# draw_network()
