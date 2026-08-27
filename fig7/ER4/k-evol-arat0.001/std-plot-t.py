import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, AutoMinorLocator, MaxNLocator


plt.rcParams['font.size'] = 18
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['mathtext.fontset'] = 'cm'
plt.rcParams['axes.labelsize'] = 24
plt.rcParams['lines.linewidth'] = 1
plt.rcParams['lines.markeredgewidth'] = 1
plt.rcParams['lines.markerfacecolor'] = 'none'

labels =  ['C',       'S',       'IC',      'ID',      'SC',      'SD']
colors =  ['blue', '#ff5100', 'red', '#004d33', 'purple', 'magenta', '#8000ff']
markers = ['s',       '^',        '>',      '<',       'o',       'v']

x_range=np.arange(1, 10.1, 1)
y_range=np.arange(0, 1.1, 0.1)



def plot_data(files, col, colors, labels, markers):
    all_data = []
    for file in files:
        # all_data.append(np.loadtxt(file, dtype=float, comments='#', delimiter=',').transpose())
        all_data.append(pd.read_csv(file, dtype=float, comment='#', delimiter=','))

    print(all_data[0])

    fig, ax = plt.subplots(1, 1, figsize=(5.5, 4))

    
    ax.plot(all_data[0]['degree'], all_data[0]['avg_rho_c'], marker=markers[0], linestyle='-', color=colors[0], label=r'$\rho_C$')

    ax.plot(all_data[0]['degree'], all_data[0]['avg_rho_i'], marker=markers[1], linestyle='-', color=colors[2], label=r'$\rho_I$')

    ax.legend(frameon=False)
    ax.yaxis.set_minor_locator(AutoMinorLocator(5))
    ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax.tick_params(axis='both', direction='in', which='major', length=5)
    ax.tick_params(axis='both', direction='in', which='minor', length=2)
    # ax.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelbottom=False)
    ax.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelbottom=True)
    ax.set_ylim([0, 1])
    ax.set_xticks([0,1,2,3,4,5,6,7,8,9,10,11,12,13])

    # ax[0][0].set_title('(a)')
    # ax[0][1].set_title('(b)')

    ax.set_xlabel(r'$k$')
    ax.set_ylabel(r'$\rho$')
    # ax[2][1].set_xlabel("Time")

    fig.subplots_adjust(left=0.13, right=0.95, bottom=0.18, wspace=0.25)
    # plt.tight_layout()
    

    plt.savefig("k-evol-ER4.png", dpi=300)
    plt.show()

    

files = ['./avg.csv',]

plot_data(files, col=1, colors=colors, labels=labels, markers=markers)
