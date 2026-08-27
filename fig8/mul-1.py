#!/usr/bin/python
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
colors =  ['#004d33', 'purple', '#8000ff', 'darkorange', 'blue', 'red']
markers = ['^',        '>',      '<',       'v']

labels =  ['C',       'S',       'IC',      'ID',      'SC',      'SD']
colors =  ['blue', 'red', '#004d33', 'purple', '#fe420f', 'maroon']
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

    # r-rhoC
    ax_0 = ax[0][0]
    ax_0.plot(all_data[0][0][::2], all_data[0][1][::2], marker=markers[0], linestyle='-', markerfacecolor='none', color=colors[0], label=r'$ER-BA$')
    ax_0.plot(all_data[1][0][::2], all_data[1][1][::2], marker='none', linestyle='-',linewidth=1.5, markerfacecolor='none', color='k', label=r'$ER$')
    ax_0.plot(all_data[2][0][::2], all_data[2][1][::2], marker='none', linestyle='--', linewidth=1.5, markerfacecolor='none', color='k', label=r'$BA$')

    ax_0.set_xlabel(r'$r$')
    ax_0.set_ylabel(r'$\rho_C$')
    loc0='lower right'
    # ax_0.legend(frameon=False, fontsize=20)
    ax_0.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_0.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_0.set_xticks([1, 5.5, 10])
    # ax_0.set_xlim([0.8, 5.2])
    ax_0.set_ylim([-0.08, 1.08])
    ax_0.set_yticks([0, 0.5, 1])
    ax_0.tick_params(axis='both', direction='in', which='major', length=9)
    ax_0.tick_params(axis='both', direction='in', which='minor', length=5)
    ax_0.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=True)
    ax_0.text(0.05, 0.95, '(a)', transform=ax_0.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    # r-rhoI
    ax_1 = ax[0][1]
    ax_1.plot(all_data[0][0][::2], all_data[0][2][::2], marker=markers[0], linestyle='-',markerfacecolor='none', color=colors[0], label=r'$ER-BA$')
    ax_1.plot(all_data[1][0][::2], all_data[1][2][::2], marker='none', linestyle='-',linewidth=1.5, markerfacecolor='none', color='k', label=r'$ER$')
    ax_1.plot(all_data[2][0][::2], all_data[2][2][::2], marker='none', linestyle='--',linewidth=1.5, markerfacecolor='none', color='k', label=r'$BA$')
    ax_1.set_xlabel(r'$r$')
    ax_1.set_ylabel(r'$\rho_I$')
    # ax_1.yaxis.set_label_position("left")
    loc0='upper right'
    ax_1.legend(frameon=False, fontsize=20, loc=loc0)
    ax_1.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_1.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_1.set_xticks([1, 5.5, 10])
    # ax_1.set_xlim([0.8, 5.2])
    ax_1.set_ylim([-0.03, 0.43])
    ax_1.set_yticks([0, 0.2, 0.4])
    ax_1.tick_params(axis='both', direction='in', which='major', length=9)
    ax_1.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_1.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    ax_1.text(0.12, 0.95, '(b)', transform=ax_1.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    ############################3

    # a0-rhoC
    ax_2 = ax[1][0]
    ax_2.plot(all_data[3][0][::2], all_data[3][1][::2], marker=markers[0], linestyle='-', markerfacecolor='none', color=colors[0], label=r'$ER-BA$')
    ax_2.plot(all_data[4][0][::2], all_data[4][1][::2], marker='none', linestyle='-',linewidth=1.5, markerfacecolor='none', color='k', label=r'$ER$')
    ax_2.plot(all_data[5][0][::2], all_data[5][1][::2], marker='none', linestyle='--',linewidth=1.5, markerfacecolor='none', color='k', label=r'$BA$')
    ax_2.set_xlabel(r'$\alpha_0$')
    ax_2.set_ylabel(r'$\rho_C$')
    loc0='lower right'
    # ax_2.legend(frameon=False, fontsize=20)
    ax_2.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_2.yaxis.set_minor_locator(AutoMinorLocator(4))
    # ax_2.set_xticks([1, 5, 9])
    # ax_2.set_xlim([0.75, 9.25])
    ax_2.set_ylim([-0.08, 1.08])
    ax_2.set_yticks([0, 0.5, 1])
    ax_2.tick_params(axis='both', direction='in', which='major', length=9)
    ax_2.tick_params(axis='both', direction='in', which='minor', length=5)
    ax_2.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=True)
    ax_2.text(0.05, 0.95, '(c)', transform=ax_2.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    # a0-rhoI
    ax_3 = ax[1][1]
    ax_3.plot(all_data[3][0][::2], all_data[3][2][::2], marker=markers[0], linestyle='-',markerfacecolor='none', color=colors[0], label=r'$ER-BA$')
    ax_3.plot(all_data[4][0][::2], all_data[4][2][::2], marker='none', linestyle='-',linewidth=1.5, markerfacecolor='none', color='k', label=r'$ER$')
    ax_3.plot(all_data[5][0][::2], all_data[5][2][::2], marker='none', linestyle='--',linewidth=1.5, markerfacecolor='none', color='k', label=r'$BA$')
    ax_3.set_xlabel(r'$\alpha_0$')
    ax_3.set_ylabel(r'$\rho_I$')
    # ax_3.yaxis.set_label_position("left")
    loc0='upper right'
    # ax_3.legend(frameon=False, fontsize=20, loc=loc0)
    ax_3.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_3.yaxis.set_minor_locator(AutoMinorLocator(5))
    # ax_3.set_xticks([1, 5, 9])
    # ax_3.set_xlim([0.75, 9.12])
    ax_3.set_ylim([-0.03, 0.63])
    ax_3.set_yticks([0, 0.3, 0.6])
    ax_3.tick_params(axis='both', direction='in', which='major', length=9)
    ax_3.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_3.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    ax_3.text(0.05, 0.95, '(d)', transform=ax_3.transAxes, fontsize=30, fontweight='bold', va='top', color='black')
    
    plt.savefig('mul-1.png', dpi=300)
    # plt.show()






BAER = './MULT/BAER/'
ERBA = './MULT/ERBA/'
ER = './ER/ER4/'
BA = './BA/BA4/'


files = [
    ERBA + 'r-evol/nonzero.txt', #0
    ER   + 'r-evol/nonzero.txt', #1
    BA   + 'r-evol/nonzero.txt', #2
   
    # a0
    ERBA + 'a0-evol/nonzero.txt', #3
    ER   + 'a0-evol/nonzero.txt', #4
    BA   + 'a0-evol/nonzero.txt', #5
]

plot_data(files, col=0, colors=colors, labels=labels, markers=markers)
