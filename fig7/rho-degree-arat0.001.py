import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, AutoMinorLocator, MaxNLocator
import math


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
        all_data.append(pd.read_csv(file, dtype=float, comment='#', delimiter=','))

    fig, ax = plt.subplots(1, 2, figsize=(12, 4))

    ax_0_twin = ax[0].twinx()
    ax[0].plot(all_data[0]['degree'], all_data[0]['avg_rho_c'], marker=markers[0], markerfacecolor=colors[0], linestyle='-', color=colors[0],label=r'$\left\langle k\right\rangle = 4$')
    ax_0_twin.plot(all_data[0]['degree'], all_data[0]['avg_rho_i'], marker=markers[1], markerfacecolor=colors[2], linestyle='-', color=colors[2],label=r'$\left\langle k\right\rangle = 4$')
    #
    ax[0].plot(all_data[1]['degree'], all_data[1]['avg_rho_c'], marker=markers[0],linestyle='--', color=colors[0], label=r'$\left\langle k\right\rangle =8$')
    ax_0_twin.plot(all_data[1]['degree'], all_data[1]['avg_rho_i'], marker=markers[1], linestyle='--', color=colors[2], label=r'$\left\langle k\right\rangle =8$')

    ax[0].legend(frameon=False, fontsize=18, loc=(0.5, 0.45))
    ax[0].yaxis.set_minor_locator(AutoMinorLocator(5))
    ax[0].xaxis.set_minor_locator(AutoMinorLocator(5))
    ax[0].yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax[0].tick_params(axis='both', direction='in', which='major', length=5)
    ax[0].tick_params(axis='both', direction='in', which='minor', length=2)
    ax[0].tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=False, labelbottom=True)
    ax[0].set_ylim([0, 1])
    ax[0].set_xlabel(r'$k$')
    ax[0].set_ylabel(r'$\rho_C$', rotation=0, labelpad=20)
    ax[0].text(0.01, 0.98, '(a)', transform=ax[0].transAxes, fontsize=24, fontweight='bold', va='top', color='black')
    # change left ax color
    ax[0].spines['left'].set_color(colors[0])
    ax[0].tick_params(axis='y', which='both', colors=colors[0])
    ax[0].yaxis.label.set_color(colors[0])
    for label in ax[0].get_yticklabels():
        label.set_color(colors[0])
    # right
    ax_0_twin.legend(frameon=False, fontsize=18, loc=(0.5, 0.15))
    ax_0_twin.yaxis.set_minor_locator(AutoMinorLocator(5))
    ax_0_twin.xaxis.set_minor_locator(AutoMinorLocator(5))
    ax_0_twin.yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax_0_twin.tick_params(axis='y', direction='in', which='major', length=5)
    ax_0_twin.tick_params(axis='y', direction='in', which='minor', length=2)
    ax_0_twin.tick_params(axis='y', which='both', bottom=False, top=False, left=False, right=True, labelbottom=False)
    ax_0_twin.set_ylim([0, 1])
    ax_0_twin.set_ylabel(r'$\rho_I$', rotation=0, labelpad=20)
    # change right ax color
    ax_0_twin.spines['right'].set_color(colors[2])
    ax_0_twin.tick_params(axis='y', which='both', colors=colors[2])
    ax_0_twin.yaxis.label.set_color(colors[2])
    for label in ax_0_twin.get_yticklabels():
        label.set_color(colors[2])

    ax_1_twin = ax[1].twinx()
    ax[1].plot(all_data[2]['degree'], all_data[2]['avg_rho_c'], marker=markers[0], markerfacecolor=colors[0], linestyle='-', color=colors[0], label=r'$\left\langle k\right\rangle = 4$')
    ax_1_twin.plot(all_data[2]['degree'], all_data[2]['avg_rho_i'], marker=markers[1], markerfacecolor=colors[2], linestyle='-', color=colors[2], label=r'$\left\langle k\right\rangle = 4$')
    #
    ax[1].plot(all_data[3]['degree'], all_data[3]['avg_rho_c'], marker=markers[0], linestyle='--', color=colors[0], label=r'$\left\langle k\right\rangle = 8$')
    ax_1_twin.plot(all_data[3]['degree'], all_data[3]['avg_rho_i'], marker=markers[1], linestyle='--', color=colors[2], label=r'$\left\langle k\right\rangle = 8$')

    ax[1].legend(frameon=False, fontsize=18, loc=(0.55,0.6))
    ax[1].yaxis.set_minor_locator(AutoMinorLocator(5))
    ax[1].yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax[1].tick_params(axis='both', direction='in', which='major', length=5)
    ax[1].tick_params(axis='both', direction='in', which='minor', length=2)
    # ax[1].tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelbottom=False)
    ax[1].tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=False, labelbottom=True)
    ax[1].set_ylim([0.5, 1])
    ax[1].set_xlabel(r'$k$')
    ax[1].set_ylabel(r'$\rho_C$', rotation=0, labelpad=20)
    # def forward(x):
    #     return np.log2(x)
    # def inverse(x):
    #     return 2**x
    # ax[1].set_xscale('functionlog', functions=(forward, inverse))
    ax[1].set_xscale('log')
    ax[1].text(0.01, 0.98, '(b)', transform=ax[1].transAxes, fontsize=24, fontweight='bold', va='top', color='black')
    # change left ax color
    ax[1].spines['left'].set_color(colors[0])
    ax[1].tick_params(axis='y', which='both', colors=colors[0])
    ax[1].yaxis.label.set_color(colors[0])
    for label in ax[1].get_yticklabels():
        label.set_color(colors[0])
    # right panel
    ax_1_twin.legend(frameon=False, fontsize=18, loc=(0.55,0.3))
    ax_1_twin.yaxis.set_minor_locator(AutoMinorLocator(5))
    ax_1_twin.yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax_1_twin.tick_params(axis='y', direction='in', which='major', length=5)
    ax_1_twin.tick_params(axis='y', direction='in', which='minor', length=2)
    ax_1_twin.tick_params(axis='y', which='both', bottom=False, top=False, left=False, right=True, labelbottom=False)
    ax_1_twin.set_ylim([0, 0.2])
    ax_1_twin.set_ylabel(r'$\rho_I$', rotation=0, labelpad=20)
    # change right ax color
    ax_1_twin.spines['right'].set_color(colors[2])
    ax_1_twin.tick_params(axis='y', which='both', colors=colors[2])
    ax_1_twin.yaxis.label.set_color(colors[2])
    for label in ax_1_twin.get_yticklabels():
        label.set_color(colors[2])


    # fig.subplots_adjust(left=0.13, right=0.9, bottom=0.18, wspace=0.25)
    plt.tight_layout()
    

    plt.savefig("rho-degree-arat0.001.png", dpi=300)
    plt.show()

    

files = [
    './ER4/k-evol-arat0.001/avg.csv',
    './ER8/k-evol-arat0.001/avg.csv',
    './BA4/k-evol-arat0.001/avg.csv',
    './BA8/k-evol-arat0.001/avg.csv',
    ]

plot_data(files, col=1, colors=colors, labels=labels, markers=markers)
