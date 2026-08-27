import numpy as np
import pandas as pd

adjmtrx = np.zeros((329, 329), dtype=int)

metadata = np.loadtxt('metadata_2013.txt', dtype=int, delimiter='\t', usecols=0).transpose()
sorted_list = np.sort(metadata)
friend_net = np.loadtxt('Friendship-network_data_2013.csv',  dtype=int, delimiter=' ').transpose()


ID_INDX = {}
for i in range(len(sorted_list)):
    ID_INDX[sorted_list[i]] = i


for i in range(len(friend_net[0])):
    I = ID_INDX[friend_net[0][i]]
    J = ID_INDX[friend_net[1][i]]
    adjmtrx[I][J] = 1
    adjmtrx[J][I] = 1

df = pd.DataFrame(adjmtrx)
df = df[df.sum(axis=1) != 0]
df = df.loc[:, df.sum(axis=0) != 0]

adj = df.to_numpy(dtype=int)
print(np.shape(adj))
np.savetxt('friendship.adj', adj, fmt='%d', delimiter=',', newline='\n')
np.savetxt('friendship.network', adj, fmt='%d', delimiter=' ', newline=' ')
