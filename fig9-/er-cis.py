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
plt.rcParams['lines.markeredgewidth'] = 1.5
plt.rcParams['lines.markersize'] = 10
plt.rcParams['lines.markerfacecolor'] = 'none'

labels =  ['C',       'S',       'IC',      'ID',      'SC',      'SD']
colors =  ['blue', 'red', '#004d33', 'purple', 'darkorange', '#8000ff']
markers = ['s',       'o',       '^',        '>',      '<',       'v']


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
    ax_0.plot(all_data[0][0][::2], all_data[0][1][::2], marker=markers[0], linestyle='-', markerfacecolor='none', color=colors[0], label='Constant '+r'$c_{i}$')
    ax_0.plot(all_data[1][0][::2], all_data[1][1][::2], marker=markers[1], linestyle='-', markerfacecolor='none', color=colors[1], label='Uniform ' +r'$c_{I}$')
    # ax_0.plot(all_data[2][0][::2], all_data[2][1][::2], marker=markers[2], linestyle='-', markerfacecolor='none', color=colors[2], label=r'$c_{I}\propto \rho_I$')    
    ax_0.set_xlabel(r'$r$')
    ax_0.set_ylabel(r'$\rho_C$')
    loc0='lower right'
    # ax_0.legend(frameon=False, fontsize=10)
    ax_0.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_0.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_0.set_xticks([1, 2, 3, 4])
    ax_0.set_xlim([0.8, 4.2])
    ax_0.set_ylim([-0.03, 1.05])
    ax_0.set_yticks([0, 0.5, 1])
    ax_0.tick_params(axis='both', direction='in', which='major', length=9)
    ax_0.tick_params(axis='both', direction='in', which='minor', length=5)
    ax_0.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=True)
    ax_0.text(0.05, 0.95, '(a)', transform=ax_0.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    # r-I
    ax_1 = ax[0][1]
    ax_1.plot(all_data[0][0][::2], all_data[0][2][::2], marker=markers[0], linestyle='-',markerfacecolor='none', color=colors[0], label='Constant '+r'$c_{I}$')
    ax_1.plot(all_data[1][0][::2], all_data[1][2][::2], marker=markers[1], linestyle='-',markerfacecolor='none', color=colors[1], label='Uniform '+r'$c_{I}$')
    # ax_1.plot(all_data[2][0][::2], all_data[2][2][::2], marker=markers[2], linestyle='-',markerfacecolor='none', color=colors[2], label=r'$c_{I}\propto \rho_I$')
    ax_1.set_xlabel(r'$r$')
    ax_1.set_ylabel(r'$\rho_I$')
    # ax_1.yaxis.set_label_position("left")
    loc0='upper right'
    ax_1.legend(frameon=False, fontsize=20, loc=loc0)
    ax_1.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_1.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_1.set_xticks([1, 2, 3, 4])
    ax_1.set_xlim([0.8, 4.2])
    ax_1.set_ylim([-0.03, 1.05])
    ax_1.set_yticks([0, 0.5, 1.])
    ax_1.tick_params(axis='both', direction='in', which='major', length=9)
    ax_1.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_1.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    ax_1.text(0.05, 0.95, '(b)', transform=ax_1.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    ############################3

    # a0-C
    ax_2 = ax[1][0]
    ax_2.plot(all_data[3][0][::3], all_data[3][1][::3], marker=markers[0], linestyle='-', markerfacecolor='none', color=colors[0], label=r'$Constant c_{i}$')
    ax_2.plot(all_data[4][0][::3], all_data[4][1][::3], marker=markers[1], linestyle='-', markerfacecolor='none', color=colors[1], label=r'$Uniform c_{i}$')
    # ax_2.plot(all_data[5][0][::3], all_data[5][1][::3], marker=markers[2], linestyle='-', markerfacecolor='none', color=colors[2], label=r'$c_{I}\propto \rho_I$')
    ax_2.set_xlabel(r'$\alpha_0$')
    ax_2.set_ylabel(r'$\rho_C$')
    loc0='lower right'
    # ax_2.legend(frameon=False, fontsize=24)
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
    ax_3.plot(all_data[3][0][::3], all_data[3][2][::3], marker=markers[0], linestyle='-',markerfacecolor='none', color=colors[0], label=r'$Constant c_{i}$')
    ax_3.plot(all_data[4][0][::3], all_data[4][2][::3], marker=markers[1], linestyle='-',markerfacecolor='none', color=colors[1], label=r'$Uniform c_{i}$')
    # ax_3.plot(all_data[5][0][::3], all_data[5][2][::3], marker=markers[2], linestyle='-',markerfacecolor='none', color=colors[2], label=r'$c_{I}\propto \rho_I$')
    ax_3.set_xlabel(r'$\alpha_0$')
    ax_3.set_ylabel(r'$\rho_I$')
    # ax_3.yaxis.set_label_position("left")
    loc0='upper right'
    # ax_3.legend(frameon=False, fontsize=20, loc=loc0)
    ax_3.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_3.yaxis.set_minor_locator(AutoMinorLocator(5))
    # ax_3.set_xticks([1, 5, 9])
    # ax_3.set_xlim([0.75, 9.12])
    ax_3.set_ylim([-0.03, 0.73])
    ax_3.set_yticks([0, 0.35, 0.7])
    ax_3.tick_params(axis='both', direction='in', which='major', length=9)
    ax_3.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_3.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    ax_3.text(0.05, 0.95, '(d)', transform=ax_3.transAxes, fontsize=30, fontweight='bold', va='top', color='black')
    
    plt.savefig('er-cis.png', dpi=300)
    # plt.show()






er4_reg = './ER/'
er4_cih = './CI_HTRO/er/'
er4_cirhodep = './CI_RHOI_DEP/er/'


files = [
    # r
    er4_reg+'r-evol/nonzero.txt',      # 0
    er4_cih+'r-evol/nonzero.txt',      # 1
    er4_cirhodep+'r-evol/nonzero.txt', # 2
    # a0
    er4_reg+'a0-evol/nonzero.txt',      # 3
    er4_cih+'a0-evol/nonzero.txt',      # 4
    er4_cirhodep+'a0-evol/nonzero.txt', # 5
]

plot_data(files, col=0, colors=colors, labels=labels, markers=markers)
