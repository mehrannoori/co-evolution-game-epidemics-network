import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, AutoMinorLocator, MaxNLocator
from mpl_toolkits.axes_grid1 import Divider, Size
import os

plt.rcParams['font.size'] = 30
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['mathtext.fontset'] = 'cm'
plt.rcParams['axes.labelsize'] = 40
plt.rcParams['lines.linewidth'] = 1
plt.rcParams['lines.markeredgewidth'] = 1.1
plt.rcParams['lines.markersize'] = 7
plt.rcParams['lines.markerfacecolor'] = 'none'

labels =  ['C',       'S',       'IC',      'ID',      'SC',      'SD']
colors =  ['blue', 'green', 'red', 'darkorange', 'purple', "#E0E400", "#9d00bd", "#813e00", 'brown', 'tab:orange', '#004d33', '#8000ff']
markers = ['s', 'o', 'x', '*', '^', '>', '<', 'v', '*', ]


def plot_data(files, col, colors, labels, markers):
    all_data = []
    for file in files:
        all_data.append(np.loadtxt(file, dtype=float, comments='#', delimiter=',').transpose())

    fig, ax = plt.subplots(2, 2, figsize=(11, 8),
    constrained_layout=True
    )
    # fig.text(0.5, 0.04, r'$r$', ha='center', fontsize=40)
    # fig.text(0.04, 0.5, r'$\rho_C$'+'\t', va='center', fontsize=40)

    # r-C
    ax_0 = ax[0][0]
    ax_0.plot(all_data[0][0][::1], all_data[0][1][::1], marker=markers[0], linestyle='-', markerfacecolor='none', color=colors[0], label=r'Constant' )
    ax_0.plot(all_data[2][0][::1], all_data[2][1][::1], marker=markers[2], linestyle='-', markerfacecolor='none', color=colors[2], label=r'Normal'   )
    ax_0.plot(all_data[1][0][::1], all_data[1][1][::1], marker=markers[1], linestyle='-', markerfacecolor='none', color=colors[1], label=r'Uniform'  )
    ax_0.plot(all_data[3][0][::1], all_data[3][1][::1], marker=markers[3], linestyle='-', markerfacecolor='none', color=colors[3], label=r'Power-law')
    # ax_0.plot(all_data[4][0][::1], all_data[4][1][::1], marker=markers[4], linestyle='-', markerfacecolor='none', color=colors[4], label=r'Bimodal' )
    # ax_0.plot(all_data[1][0][::1], all_data[1][1][::1], marker=markers[1], linestyle='-', markerfacecolor='none', color=colors[1], label=r'$Log-Normal$')
    # ax_0.plot(all_data[6][0][::1], all_data[6][1][::1], marker=markers[6], linestyle='-', markerfacecolor='none', color=colors[6], label=r'$Begative Corrolated$')
    # ax_0.plot(all_data[7][0][::1], all_data[7][1][::1], marker=markers[7], linestyle='-', markerfacecolor='none', color=colors[7], label=r'$Positive Corrolated$')
       
    ax_0.set_xlabel(r'$r$')
    ax_0.set_ylabel(r'$\rho_C$')
    loc0='lower right'
    ax_0.legend(frameon=False, fontsize=16, handletextpad=0.01, labelspacing=0.05, loc=(0.01, 0.65))
    ax_0.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_0.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_0.set_xticks([1, 3, 5])
    ax_0.set_xlim([0.8, 5.2])
    ax_0.set_ylim([-0.03, 1.05])
    ax_0.set_yticks([0, 0.5, 1])
    ax_0.tick_params(axis='both', direction='in', which='major', length=9)
    ax_0.tick_params(axis='both', direction='in', which='minor', length=5)
    ax_0.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=True)
    ax_0.text(0.85, 0.90, '(a)', transform=ax_0.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    # r-I
    ax_1 = ax[0][1]
    ax_1.plot(all_data[0][0][::1], all_data[0][2][::1], marker=markers[0], linestyle='-',markerfacecolor='none', color=colors[0], label=r'Constant' )
    ax_1.plot(all_data[2][0][::1], all_data[2][2][::1], marker=markers[2], linestyle='-',markerfacecolor='none', color=colors[2], label=r'Normal'   )
    ax_1.plot(all_data[1][0][::1], all_data[1][2][::1], marker=markers[1], linestyle='-',markerfacecolor='none', color=colors[1], label=r'Uniform'  )
    ax_1.plot(all_data[3][0][::1], all_data[3][2][::1], marker=markers[3], linestyle='-',markerfacecolor='none', color=colors[3], label=r'Power-law')
    # ax_1.plot(all_data[4][0][::1], all_data[4][2][::1], marker=markers[4], linestyle='-',markerfacecolor='none', color=colors[4], label=r'Bimodal' )
    # ax_1.plot(all_data[1][0][::1], all_data[1][2][::1], marker=markers[1], linestyle='-',markerfacecolor='none', color=colors[1], label=r'$Log-Normal$')
    # ax_1.plot(all_data[6][0][::1], all_data[6][2][::1], marker=markers[6], linestyle='-',markerfacecolor='none', color=colors[6], label=r'$Begative Corrolated$')
    # ax_1.plot(all_data[7][0][::1], all_data[7][2][::1], marker=markers[7], linestyle='-',markerfacecolor='none', color=colors[7], label=r'$Positive Corrolated$')
    ax_1.set_xlabel(r'$r$')
    ax_1.set_ylabel(r'$\rho_I$')
    # ax_1.yaxis.set_label_position("left")
    loc0='upper right'
    ax_1.legend(frameon=False, fontsize=16, loc=loc0, bbox_to_anchor=(1.03, 1), handletextpad=0.01, labelspacing=0.05)
    ax_1.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_1.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_1.set_xticks([1, 3, 5])
    ax_1.set_xlim([0.8, 5.2])
    ax_1.set_ylim([-0.03, 1.05])
    ax_1.set_yticks([0, 0.5, 1.])
    ax_1.tick_params(axis='both', direction='in', which='major', length=9)
    ax_1.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_1.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    ax_1.text(0.05, 0.90, '(b)', transform=ax_1.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    ############################3

    # a0-C
    ax_2 = ax[1][0]
    ax_2.plot(all_data[4][0][::1], all_data[4][1][::1], marker=markers[0], linestyle='-', markerfacecolor='none', color=colors[0], label=r'Constant' )
    ax_2.plot(all_data[6][0][::1], all_data[6][1][::1], marker=markers[2], linestyle='-', markerfacecolor='none', color=colors[2], label=r'Normal'   )
    ax_2.plot(all_data[5][0][::1], all_data[5][1][::1], marker=markers[1], linestyle='-', markerfacecolor='none', color=colors[1], label=r'Uniform'  )
    ax_2.plot(all_data[7][0][::1], all_data[7][1][::1], marker=markers[3], linestyle='-', markerfacecolor='none', color=colors[3], label=r'Power-law')
    # ax_2.plot(all_data[9][0][::1], all_data[9][1][::1], marker=markers[4], linestyle='-', markerfacecolor='none', color=colors[4], label=r'Bimodal' )
    # ax_2.plot(all_data[9 ][0][::1], all_data[9 ][1][::1], marker=markers[1], linestyle='-', markerfacecolor='none', color=colors[1], label=r'$Log-Normal$')
    # ax_2.plot(all_data[14][0][::1], all_data[14][1][::1], marker=markers[6], linestyle='-', markerfacecolor='none', color=colors[6], label=r'$Begative Corrolated$')
    # ax_2.plot(all_data[15][0][::1], all_data[15][1][::1], marker=markers[7], linestyle='-', markerfacecolor='none', color=colors[7], label=r'$Positive Corrolated$')

    ax_2.set_xlabel(r'$\alpha_0$')
    ax_2.set_ylabel(r'$\rho_C$')
    loc0='lower right'
    ax_2.legend(frameon=False, fontsize=16, handletextpad=0.01, labelspacing=0.05, loc=(0.01, 0.48))
    ax_2.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_2.yaxis.set_minor_locator(AutoMinorLocator(4))
    # ax_2.set_xticks([1, 5, 9])
    # ax_2.set_xlim([0.75, 9.25])
    ax_2.set_ylim([-0.03, 0.83])
    ax_2.set_yticks([0, 0.4, 0.8])
    ax_2.tick_params(axis='both', direction='in', which='major', length=9)
    ax_2.tick_params(axis='both', direction='in', which='minor', length=5)
    ax_2.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=True)
    ax_2.text(0.05, 0.95, '(c)', transform=ax_2.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    # a0-I
    ax_3 = ax[1][1]
    ax_3.plot(all_data[4][0][::1], all_data[4][2][::1], marker=markers[0], linestyle='-', markerfacecolor='none', color=colors[0], label=r'Constant' )
    ax_3.plot(all_data[6][0][::1], all_data[6][2][::1], marker=markers[2], linestyle='-', markerfacecolor='none', color=colors[2], label=r'Normal'   )
    ax_3.plot(all_data[5][0][::1], all_data[5][2][::1], marker=markers[1], linestyle='-', markerfacecolor='none', color=colors[1], label=r'Uniform'  )
    ax_3.plot(all_data[7][0][::1], all_data[7][2][::1], marker=markers[3], linestyle='-', markerfacecolor='none', color=colors[3], label=r'Power-law')
    # ax_3.plot(all_data[9][0][::2], all_data[9][2][::2], marker=markers[4], linestyle='-', markerfacecolor='none', color=colors[4], label=r'Bimodal' )
    # ax_3.plot(all_data[9 ][0][::1], all_data[9 ][2][::1], marker=markers[1], linestyle='-', markerfacecolor='none', color=colors[1], label=r'$Log-Normal$')
    # ax_3.plot(all_data[14][0][::1], all_data[14][1][::1], marker=markers[6], linestyle='-', markerfacecolor='none', color=colors[6], label=r'$Begative Corrolated$')
    # ax_3.plot(all_data[15][0][::1], all_data[15][1][::1], marker=markers[7], linestyle='-', markerfacecolor='none', color=colors[7], label=r'$Positive Corrolated$')
    ax_3.set_xlabel(r'$\alpha_0$')
    ax_3.set_ylabel(r'$\rho_I$')
    # ax_3.yaxis.set_label_position("left")
    loc0='upper right'
    ax_3.legend(frameon=False, fontsize=16, handletextpad=0.01, labelspacing=0.05, loc=(0.64, 0.3))
    ax_3.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_3.yaxis.set_minor_locator(AutoMinorLocator(5))
    # ax_3.set_xticks([1, 5, 9])
    # ax_3.set_xlim([0.75, 9.12])
    # ax_3.set_ylim([-0.03, 0.73])
    # ax_3.set_yticks([0, 0.35, 0.7])
    ax_3.tick_params(axis='both', direction='in', which='major', length=9)
    ax_3.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_3.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    ax_3.text(0.05, 0.95, '(d)', transform=ax_3.transAxes, fontsize=30, fontweight='bold', va='top', color='black')
    
    plt.savefig('er-cis-r-a0.png', dpi=300)
    # plt.show()









files = [
    # r
    './er/r-evol/regular/output.result',
    './er/r-evol/uniform/output.result',
    './er/r-evol/normal/output.result',
    './er/r-evol/power/output.result',
    # a0
    './er/a0-evol/regular/output.result',
    './er/a0-evol/uniform/output.result',
    './er/a0-evol/normal/output.result',
    './er/a0-evol/power/output.result',
]

plot_data(files, col=0, colors=colors, labels=labels, markers=markers)
