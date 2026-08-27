import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

filename = 'ia-infect-dublin.mtx'

data = np.loadtxt(filename, comments='%', delimiter=' ', usecols=(0, 1), dtype=int)[1:]

num_nodes = 410
A = np.zeros((num_nodes, num_nodes), dtype=int)
for i, j in data:
    A[i-1][j-1] = 1
    A[j-1][i-1] = 1

df = pd.DataFrame(A)
df = df[df.sum(axis=1) != 0]
df = df.loc[:, df.sum(axis=0) != 0]
adjmtx = df.to_numpy(dtype=int)

np.savetxt('dublin.network', A, delimiter=' ', newline=' ', fmt='%d')
np.savetxt('dublin.adj', A, delimiter=',', newline='\n', fmt='%d')