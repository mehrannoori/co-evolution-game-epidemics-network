import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, AutoMinorLocator, MaxNLocator
from mpl_toolkits.axes_grid1 import Divider, Size
from matplotlib.ticker import FuncFormatter
import os

plt.rcParams['font.size'] = 30
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['mathtext.fontset'] = 'cm'
plt.rcParams['axes.labelsize'] = 40
plt.rcParams['lines.linewidth'] = 2
plt.rcParams['lines.markeredgewidth'] = 1.5
plt.rcParams['lines.markersize'] = 10
plt.rcParams['lines.markerfacecolor'] = 'none'

labels =  ['C',       'S',       'IC',      'ID',      'SC',      'SD']
colors =  ['#004d33', 'purple', '#8000ff', 'darkorange', 'blue', 'red']
markers = ['none', 'none', 'none', '^',        '>',      '<',       'v']

labels =  ['C',       'S',       'IC',      'ID',      'SC',      'SD']
colors =  ['blue', 'red', '#004d33', 'purple', 'darkorange', "#e44800"]
# colors =  plt.cm.hsv(np.linspace(0, 1, 11))  # 10 distinct colors

markers = ['none', 'none', 'none','none', 'none', 'none', '^',        '>',      '<',       'v']

SQ = 0
ER = 0
BA = 10

def plot_data(files, col, colors, labels, markers):
    all_data = []
    for file in files:
        all_data.append(np.loadtxt(file, dtype=float, comments='#', delimiter=',').transpose())

    fig, ax = plt.subplots(2, 2, figsize=(11, 6),
    constrained_layout=True
    )
    step = 5500
    
    ax_er_c = ax[0][0]
    # for i in range(0,4):
    #     ax_er_c.plot(all_data[ER+i][0][::step], all_data[ER+i][1][::step], color=colors[i], linestyle='-',markerfacecolor='none', label=f'{i}')
    ax_er_c.plot(all_data[0][0][::step], all_data[0][1][::step], color=colors[0], marker=markers[1], linestyle='-',markerfacecolor='none', label=r'$ER$')
    ax_er_c.plot(all_data[1][0][::step], all_data[1][1][::step], color=colors[1], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$ER$')
    # ax_er_c.plot(all_data[ER+3][0][::step], all_data[ER+3][1][::step], marker=markers[3], linestyle='-',markerfacecolor='none', label=r'$BA$')
    # ax_er_c.plot(all_data[ER+4][0][::step], all_data[ER+4][1][::step], marker=markers[4], linestyle='-',markerfacecolor='none', label=r'$BA$')
    # ax_er_c.plot(all_data[ER+5][0][::step], all_data[ER+5][1][::step], marker=markers[4], linestyle='-',markerfacecolor='none', label=r'$BA$')
    # ax_er_c.plot(all_data[ER+6][0][::step], all_data[ER+6][1][::step], marker=markers[4], linestyle='-',markerfacecolor='none', label=r'$BA$')
    # ax_er_c.plot(all_data[ER+7][0][::step], all_data[ER+7][1][::step], marker=markers[4], linestyle='-',markerfacecolor='none', label=r'$BA$')
    # ax_er_c.plot(all_data[ER+8][0][::step], all_data[ER+8][1][::step], marker=markers[4], linestyle='-',markerfacecolor='none', label=r'$BA$')
    # ax_er_c.plot(all_data[ER+9][0][::step], all_data[ER+9][1][::step], marker=markers[4], linestyle='-',markerfacecolor='none', label=r'$BA$')

    # ax_er_c.set_xlabel(r'$Time [MCS]$', fontsize=18)
    ax_er_c.set_ylabel(r'$\rho_C$')
    # ax_er_c.yaxis.set_label_position("left")
    loc0='upper right'
    # ax_er_c.legend(frameon=False, fontsize=24, loc=loc0)
    ax_er_c.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_er_c.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_er_c.set_xticks([0, 1e6])
    ax_er_c.set_xlim([-10000, 1e+6])
    ax_er_c.set_ylim([0.3, 0.7])
    ax_er_c.set_yticks([0.3, 0.7])
    # ax_er_c.set_xscale('log')
    ax_er_c.tick_params(axis='x', pad=10)
    ax_er_c.tick_params(axis='both', direction='in', which='major', length=9)
    ax_er_c.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_er_c.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=False)
    ax_er_c.text(0.05, 0.95, '(a)', transform=ax_er_c.transAxes, fontsize=30, fontweight='bold', va='top', color='black')

    # rhoI in increased r
    ax_er_i = ax[0][1]
    # for i in range(0, 4):
        # ax_er_i.plot(all_data[ER+i][0][::step], all_data[ER+i][2][::step], color=colors[i], linestyle='-',markerfacecolor='none', label=f'{i}')
    ax_er_i.plot(all_data[0][0][::step], all_data[0][2][::step], color=colors[0], marker=markers[1], linestyle='-',markerfacecolor='none', label=r'$ER$')
    ax_er_i.plot(all_data[1][0][::step], all_data[1][2][::step], color=colors[1], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$ER$')
    # ax_er_i.plot(all_data[ER+3][0][::step], all_data[ER+3][2][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$BA$')
    # ax_er_i.plot(all_data[ER+4][0][::step], all_data[ER+4][2][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$BA$')
    # ax_er_i.plot(all_data[ER+5][0][::step], all_data[ER+5][2][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$BA$')
    # ax_er_i.plot(all_data[ER+6][0][::step], all_data[ER+6][2][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$BA$')
    # ax_er_i.plot(all_data[ER+7][0][::step], all_data[ER+7][2][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$BA$')
    # ax_er_i.plot(all_data[ER+8][0][::step], all_data[ER+8][2][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$BA$')
    # ax_er_i.plot(all_data[ER+9][0][::step], all_data[ER+9][2][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$BA$')
    # ax_er_i.set_xlabel(r'$Time [MCS]$', fontsize=18)
    ax_er_i.set_ylabel(r'$\rho_I$')
    # ax_er_i.yaxis.set_label_position("left")
    loc0='upper right'
    # ax_er_i.legend(frameon=False, fontsize=24, loc=loc0)
    ax_er_i.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_er_i.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_er_i.set_xticks([0, 1e6])
    ax_er_i.set_xlim([-10000, 1e+6])
    ax_er_i.set_ylim([0, 0.5])
    ax_er_i.set_yticks([0, 0.5])
    # ax_er_i.set_xscale('log')
    ax_er_i.tick_params(axis='x', pad=10)
    ax_er_i.tick_params(axis='both', direction='in', which='major', length=9)
    ax_er_i.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_er_i.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=False)
    ax_er_i.text(0.05, 0.95, '(b)', transform=ax_er_i.transAxes, fontsize=30, fontweight='bold', va='top', color='black')
    


    ax_er_z_c = ax[1][0]
    # for i in range(10, 20):
        # ax_er_z_c.plot(all_data[ER+i][0][::step], all_data[ER+i][1][::step], color=colors[i-10], linestyle='-',markerfacecolor='none', label=f'{i}')
    # ax_er_z_c.plot(all_data[ER+10][0][::step], all_data[ER+10][1][::step], marker=markers[1], linestyle='-',markerfacecolor='none', label=r'$6$')
    ax_er_z_c.plot(all_data[2][0][::step], all_data[2][1][::step], color=colors[0], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')
    # ax_er_z_c.plot(all_data[ER+12][0][::step], all_data[ER+12][1][::step], color=colors[1], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')
    ax_er_z_c.plot(all_data[3][0][::step], all_data[3][1][::step], color=colors[1], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')
    # ax_er_z_c.plot(all_data[ER+14][0][::step], all_data[ER+14][1][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')
    # ax_er_z_c.plot(all_data[ER+15][0][::step], all_data[ER+15][1][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')
    # ax_er_z_c.plot(all_data[ER+16][0][::step], all_data[ER+16][1][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')
    # ax_er_z_c.plot(all_data[ER+17][0][::step], all_data[ER+17][1][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')
    ax_er_z_c.plot(all_data[4][0][::step], all_data[4][1][::step], color=colors[2], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')

    ax_er_z_c.set_xlabel(r'$Time [MCS]$', fontsize=24)
    ax_er_z_c.set_ylabel(r'$\rho_C$')
    # ax_er_z_c.yaxis.set_label_position("left")
    loc0='upper right'
    # ax_er_z_c.legend(frameon=False, fontsize=24, loc=loc0)
    ax_er_z_c.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_er_z_c.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_er_z_c.set_xticks([0, 1e+6])
    ax_er_z_c.set_xlim([-10000, 1e+6])
    ax_er_z_c.set_ylim([-0.008, 1])
    ax_er_z_c.set_yticks([0, 1])
    # ax_er_z_c.set_xscale('log')
    # ax_er_z_c.set_yscale('log')
    ax_er_z_c.tick_params(axis='x', pad=10)
    ax_er_z_c.tick_params(axis='both', direction='in', which='major', length=9)
    ax_er_z_c.tick_params(axis='both', direction='in', which='minor', length=4)
    formatter = FuncFormatter(lambda val, _: "0" if val == 0 else r"$10^{6}$")
    ax_er_z_c.xaxis.set_major_formatter(formatter)
    # ax_er_z_c.ticklabel_format(axis='x', style='sci', scilimits=(0,0), useMathText=True)
    ax_er_z_c.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    ax_er_z_c.text(0.05, 0.95, '(c)', transform=ax_er_z_c.transAxes, fontsize=30, fontweight='bold', va='top', color='black')

    
    ax_er_z_i = ax[1][1]
    # for i in range(10, 20):
        # ax_er_z_i.plot(all_data[ER+i][0][::step], all_data[ER+i][2][::step], color=colors[i-10], linestyle='-',markerfacecolor='none', label=f'{i}')
    ax_er_z_i.plot(all_data[2][0][::step], all_data[2][2][::step], color=colors[0], marker=markers[1], linestyle='-',markerfacecolor='none', label=r'$6$')
    # ax_er_z_i.plot(all_data[ER+12][0][::step], all_data[ER+12][2][::step], color=colors[1], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')
    ax_er_z_i.plot(all_data[3][0][::step], all_data[3][2][::step], color=colors[1], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')
    # ax_er_z_i.plot(all_data[ER+4][0][::step], all_data[ER+4][2][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')
    # ax_er_z_i.plot(all_data[ER+5][0][::step], all_data[ER+5][2][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')
    # ax_er_z_i.plot(all_data[ER+6][0][::step], all_data[ER+6][2][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')
    # ax_er_z_i.plot(all_data[ER+7][0][::step], all_data[ER+7][2][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')
    ax_er_z_i.plot(all_data[4][0][::step], all_data[4][2][::step], color=colors[2], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')
    # ax_er_z_i.plot(all_data[ER+9][0][::step], all_data[ER+9][2][::step], marker=markers[2], linestyle='-',markerfacecolor='none', label=r'$7$')

    ax_er_z_i.set_xlabel(r'$Time [MCS]$', fontsize=24)
    ax_er_z_i.set_ylabel(r'$\rho_I$')
    # ax_er_z_i.yaxis.set_label_position("left")
    loc0='upper right'
    # ax_er_z_i.legend(frameon=False, fontsize=16, loc=loc0)
    ax_er_z_i.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_er_z_i.yaxis.set_minor_locator(AutoMinorLocator(4))
    # ticks = [10**i for i in range(7)]
    ax_er_z_i.set_xticks([0, 1e6])
    ax_er_z_i.set_xlim([-10000, 1e+6])
    ax_er_z_i.set_ylim([-0.003, 0.2])
    ax_er_z_i.set_yticks([0, 0.2])
    # ax_er_z_i.set_xscale('log')
    # ax_er_z_i.set_yscale('log')
    ax_er_z_i.tick_params(axis='x', pad=10)
    ax_er_z_i.tick_params(axis='both', direction='in', which='major', length=9)
    ax_er_z_i.tick_params(axis='both', direction='in', which='minor', length=4)
    formatter = FuncFormatter(lambda val, _: "0" if val == 0 else r"$10^{6}$")
    ax_er_z_i.xaxis.set_major_formatter(formatter)
    # ax_er_z_i.ticklabel_format(axis='x', style='sci', scilimits=(0,0), useMathText=True)
    ax_er_z_i.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    ax_er_z_i.text(0.05, 0.95, '(d)', transform=ax_er_z_i.transAxes, fontsize=30, fontweight='bold', va='top', color='black')

    # plt.xticks(fontsize=18)
    plt.savefig('fig1.png', dpi=300)
    # plt.show()






# sq = '../SQ/tevols/'
# er = '../ER/ER4/tevols/'
# ba = '../BA/BA4/tevols/'

er = './'


files = [
    # r=1.5 -> 0:10
    # er + 't-evol-r1.5-ens-1.dat', # 0
    er + 't-evol-r1.5-ens-2.dat',   # 1
    er + 't-evol-r1.5-ens-3.dat',   # 2
    # er + 't-evol-r1.5-ens-4.dat',   # 3
    # er + 't-evol-r1.5-ens-5.dat',   # 4
    # er + 't-evol-r1.5-ens-6.dat',   # 5
    # er + 't-evol-r1.5-ens-7.dat',   # 6
    # er + 't-evol-r1.5-ens-8.dat',   # 7
    # er + 't-evol-r1.5-ens-9.dat',   # 8
    # er + 't-evol-r1.5-ens-10.dat',  # 9
    # r=2.6 -> 10:19
    # er + 't-evol-r2.6-ens-1.dat', # 10
    er + 't-evol-r2.6-ens-2.dat', # 11
    # er + 't-evol-r2.6-ens-3.dat', # 12
    er + 't-evol-r2.6-ens-4.dat', # 13
    # er + 't-evol-r2.6-ens-5.dat', # 14
    # er + 't-evol-r2.6-ens-6.dat', # 15
    # er + 't-evol-r2.6-ens-7.dat', # 16
    # er + 't-evol-r2.6-ens-8.dat', # 17
    er + 't-evol-r2.6-ens-9.dat', # 18
    # er + 't-evol-r2.6-ens-11.dat', # 19
]



plot_data(files, col=0, colors=colors, labels=labels, markers=markers)
