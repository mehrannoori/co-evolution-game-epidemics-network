import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.ticker import MultipleLocator, AutoMinorLocator, MaxNLocator
from mpl_toolkits.axes_grid1 import Divider, Size
import os
import matplotlib.patches as patches

plt.rcParams['font.size'] = 30
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['mathtext.fontset'] = 'cm'
plt.rcParams['axes.labelsize'] = 40
plt.rcParams['lines.linewidth'] = 1
plt.rcParams['lines.markeredgewidth'] = 2
plt.rcParams['lines.markersize'] = 10
plt.rcParams['lines.markerfacecolor'] = 'none'

labels =  ['C',       'S',       'IC',      'ID',      'SC',      'SD']
colors =  ['blue', 'red', '#004d33', 'purple', '#ff5500', '#8000ff', 'k']
markers = ['s',       'o',       '.',        '.',      '<',       'v', 'd']


def plot_data(files, col, colors, labels, markers):
    all_data = []
    for file in files:
        all_data.append(np.loadtxt(file, dtype=float, comments='#', delimiter=',').transpose())

    # fig, ax = plt.subplots(2, 2, figsize=(11, 8), constrained_layout=True)
    fig = plt.figure(figsize=(11, 5), constrained_layout=True)
    gs = gridspec.GridSpec(2, 2, figure=fig, height_ratios=[2, 1.35])

    square_1 = patches.Rectangle( (0.108, 0.21), 0.24, 0.77, transform=fig.transFigure, linewidth=2, edgecolor='none', facecolor='lime', alpha=0.3)
    fig.patches.append(square_1)

    square_2 = patches.Rectangle( (0.36, 0.21), 0.07, 0.77, transform=fig.transFigure, linewidth=2, edgecolor='none', facecolor='lime', alpha=0.3)
    # fig.patches.append(square_2)

    square_3 = patches.Rectangle( (0.588, 0.21), 0.265, 0.77, transform=fig.transFigure, linewidth=2, edgecolor='none', facecolor='lime', alpha=0.3)
    fig.patches.append(square_3)

    ax_c = fig.add_subplot(gs[0, 0])
    ax_i = fig.add_subplot(gs[0, 1])
    ax_hist_c = fig.add_subplot(gs[1, 0])
    ax_hist_i = fig.add_subplot(gs[1, 1])
    # ax_liftim = fig.add_subplot(gs[2, :])
    # fig.text(0.5, 0.04, r'$r$', ha='center', fontsize=40)
    # fig.text(0.04, 0.5, r'$\rho_C$'+'\t', va='center', fontsize=40)

    # r-C
    # ax_c.plot(all_data[0][0][::], all_data[0][1][::], marker=markers[0], linestyle='none', markerfacecolor='none', color=colors[0], label=r'$SQ$')
    # zeros = [[], []]
    # for i in range(len(all_data[0][3])):
    #     if all_data[0][3][i] != 0:
    #         zeros[0].append(all_data[0][0][i])
    #         zeros[1].append(0)
    # ax_c.plot(zeros[0], zeros[1], marker=markers[0], linestyle='-', color=colors[0])
    ax_c.plot(all_data[0][0][::2], all_data[0][1][::2], marker=markers[0], linestyle='none', markerfacecolor='none', color=colors[0], label=r'$SQ$')
    zeros = [[], []]
    for i in range(len(all_data[0][3])):
        if all_data[0][3][i] != 0:
            zeros[0].append(all_data[0][0][i])
            zeros[1].append(0)   
    ax_c.plot(zeros[0][::3], zeros[1][::3], marker=markers[0], linestyle='none', color=colors[0])

    # single
    # ax_c.plot(all_data[3][0][::], all_data[3][1][::], marker='none', linestyle='-', linewidth=2.5, markerfacecolor='none', color='k', label=r'$SQ-PGG$')

    # ax_c.plot(all_data[2][0][::], all_data[2][1][::], marker=markers[2], linestyle='none', markerfacecolor='none', color=colors[2], label=r'$BA$')
    # zeros = [[], []]
    # for i in range(len(all_data[2][3])):
    #     if all_data[2][3][i] != 0:
    #         zeros[0].append(all_data[2][0][i])
    #         zeros[1].append(0)
    # ax_c.plot(zeros[0], zeros[1], marker=markers[2], linestyle='none', color=colors[2])
    # ax_c.set_xlabel(r'$r$')
    # ax_c.legend(frameon=False, fontsize=18)
    ax_c.set_ylabel(r'$\rho_C$')
    ax_c.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_c.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_c.set_xticks([1, 3, 5])
    ax_c.set_xlim([1, 5])
    ax_c.set_ylim([-0.05, 1.05])
    ax_c.set_yticks([0, 0.5, 1])
    ax_c.tick_params(axis='both', direction='in', which='major', length=9)
    ax_c.tick_params(axis='both', direction='in', which='minor', length=5)
    ax_c.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=False)
    # ax_c.text(0.05, 0.95, '(i)', transform=ax_c.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    # r-I
    # ax_i.plot(all_data[0][0][::], all_data[0][2][::], marker=markers[0], linestyle='none',markerfacecolor='none', color=colors[0], label=r'$SQ$')
    # zeros = [[], []]
    # for i in range(len(all_data[0][4])):
    #     if all_data[0][4][i] != 0:
    #         zeros[0].append(all_data[0][0][i])
    #         zeros[1].append(0)
    # ax_i.plot(zeros[0][::], zeros[1][::], marker=markers[0], linestyle='-', color=colors[0])
    # BA
    # ax_i.plot(all_data[2][0][::], all_data[2][2][::], marker=markers[2], linestyle='none', markerfacecolor='none', color=colors[2], label=r'$BA$')
    # zeros = [[], []]
    # for i in range(len(all_data[2][4])):
    #     if all_data[2][4][i] != 0:
    #         zeros[0].append(all_data[2][0][i])
    #         zeros[1].append(0)
    # ax_i.plot(zeros[0][::], zeros[1][::], marker=markers[2], linestyle='-', color=colors[2])
    
    # ER
    ax_i.plot(all_data[0][0][::2], all_data[0][2][::2], marker=markers[1], linestyle='none', markerfacecolor='none', color=colors[1], label=r'$SQ$')
    zeros = [[], []]
    for i in range(len(all_data[0][4])):
        if all_data[0][4][i] != 0:
            zeros[0].append(all_data[0][0][i])
            zeros[1].append(0)   
    ax_i.plot(zeros[0][::3], zeros[1][::3], marker=markers[1], linestyle='none', color=colors[1])

    # ax_i.set_xlabel(r'$r$')
    ax_i.set_ylabel(r'$\rho_I$')
    # ax_i.yaxis.set_label_position("left")
    loc0='upper right'
    # ax_i.legend(frameon=False, fontsize=24, loc=loc0)
    ax_i.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_i.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_i.set_xticks([1, 3, 5])
    ax_i.set_xlim([1, 5])
    ax_i.set_ylim([-0.03, 0.53])
    ax_i.set_yticks([0, 0.25, 0.5])
    ax_i.tick_params(axis='both', direction='in', which='major', length=9)
    ax_i.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_i.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=False)
    # ax_i.text(0.05, 0.95, '(ii)', transform=ax_i.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    ############################3

    # zero-C
    # ax_hist_c.plot(all_data[0][0][::], all_data[0][3][::]/100., marker=markers[0], linestyle='-', markerfacecolor='none', color=colors[0], label=r'$SQ$')
    ax_hist_c.plot(all_data[0][0][::2], all_data[0][3][::2]/100., marker=markers[2], linestyle='-', markerfacecolor='none', color=colors[6], label=r'$SQ$')
    # ax_hist_c.plot(all_data[2][0][::], all_data[2][3][::]/100., marker=markers[2], linestyle='-', markerfacecolor='none', color=colors[2], label=r'$BA$')
    ax_hist_c.set_xlabel(r'$r$')
    ax_hist_c.set_ylabel(r'$n_{0C}$')
    loc0='lower right'
    # ax_hist_c.legend(frameon=False, fontsize=24)
    ax_hist_c.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_hist_c.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_hist_c.set_xticks([1, 3, 5])
    ax_hist_c.set_xlim([1, 5])
    ax_hist_c.set_ylim([-0.05, 1.05])
    ax_hist_c.set_yticks([0, 1])
    ax_hist_c.tick_params(axis='both', direction='in', which='major', length=9)
    ax_hist_c.tick_params(axis='both', direction='in', which='minor', length=5)
    ax_hist_c.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=True)
    # ax_hist_c.text(0.03, 0.95, '(c)', transform=ax_hist_c.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    # zero-I
    # ax_hist_i.plot(all_data[0][0][::], all_data[0][4][::]/100, marker=markers[0], linestyle='-',markerfacecolor='none', color=colors[0], label=r'$SQ$')
    ax_hist_i.plot(all_data[0][0][::2], all_data[0][4][::2]/100, marker=markers[3], linestyle='-',markerfacecolor='none', color=colors[6], label=r'$n_{0I}$')
    # ax_hist_i.plot(all_data[2][0][::], all_data[2][4][::]/100, marker=markers[2], linestyle='-',markerfacecolor='none', color=colors[2], label=r'$BA$')
    ax_hist_i.plot(all_data[0][0][::2], all_data[0][5][::2], marker=markers[6], linestyle='-',markerfacecolor='none', color=colors[4], label=r'$t^*$')

    ax_hist_i.set_xlabel(r'$r$')
    ax_hist_i.set_ylabel(r'$n_{0I}$')
    # ax_hist_i.yaxis.set_label_position("left")
    loc0='upper right'
    ax_hist_i.legend(frameon=False, fontsize=25)
    leg = ax_hist_i.get_legend()
    texts = leg.get_texts()
    texts[1].set_color(colors[4])
    ax_hist_i.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_hist_i.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_hist_i.set_xticks([1, 3, 5])
    ax_hist_i.set_xlim([1, 5])
    ax_hist_i.set_ylim([-0.05, 1.05])
    ax_hist_i.set_yticks([0, 1])

    ax_hist_i_2 = ax_hist_i.twinx()
    ax_hist_i_2.set_ylabel(r'$t^*$', rotation=0)
    ax_hist_i_2.yaxis.set_label_coords(1.15, 0.65)
    ticks = ax_hist_i.get_yticks()
    new_labels = [r"$10^6$" if t == 1 else f"{int(t)}" for t in ticks]
    ax_hist_i_2.set_yticks(ticks)
    ax_hist_i_2.set_yticklabels(new_labels)

    ax_hist_i.tick_params(axis='both', direction='in', which='major', length=9)
    ax_hist_i.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_hist_i.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=False, labelleft=True, labelright=False, labeltop=False, labelbottom=True)

    ### right color change
    ax_hist_i_2.spines['right'].set_color(colors[4])
    ax_hist_i_2.tick_params(axis='y', colors=colors[4])
    ax_hist_i_2.yaxis.label.set_color(colors[4])
    for label in ax_hist_i_2.get_yticklabels():
        label.set_color(colors[4])
    ax_hist_i_2.tick_params(axis='y', direction='in', which='major', length=9, color=colors[4])
    ax_hist_i_2.tick_params(axis='y', direction='in', which='minor', length=4, color=colors[4])
    ax_hist_i_2.yaxis.set_minor_locator(AutoMinorLocator(4))

    # ax_hist_i.text(0.03, 0.9, '(d)', transform=ax_hist_i.transAxes, fontsize=30, fontweight='bold', va='top', color='black')
    

    # # lifetime-I
    # # ax_liftim.plot(all_data[0][0][::], all_data[0][5][::], marker=markers[0], linestyle='-',markerfacecolor='none', color=colors[0], label=r'$SQ$')
    # ax_liftim.plot(all_data[1][0][::], all_data[1][5][::], marker=markers[1], linestyle='-',markerfacecolor='none', color=colors[4], label=r'$ER$')
    # # ax_liftim.plot(all_data[2][0][::], all_data[2][5][::], marker=markers[2], linestyle='-',markerfacecolor='none', color=colors[2], label=r'$BA$')
    # ax_liftim.set_xlabel(r'$r$')
    # ax_liftim.set_ylabel(r'$I_{life time}$')
    # # ax_liftim.yaxis.set_label_position("left")
    # loc0='upper right'
    # # ax_liftim.legend(frameon=False, fontsize=20, loc=loc0)
    # ax_liftim.xaxis.set_minor_locator(AutoMinorLocator(4))
    # ax_liftim.yaxis.set_minor_locator(AutoMinorLocator(5))
    # ax_liftim.set_xticks([1, 3, 5])
    # ax_liftim.set_xlim([0.75, 7.25])
    # ax_liftim.set_ylim([-0.05, 1.05])
    # ax_liftim.set_yticks([0, 1])
    # ax_liftim.tick_params(axis='both', direction='in', which='major', length=9)
    # ax_liftim.tick_params(axis='both', direction='in', which='minor', length=4)
    # ax_liftim.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    # ax_liftim.text(0.03, 0.87, '(e)', transform=ax_liftim.transAxes, fontsize=30, fontweight='bold', va='top', color='black')

    plt.savefig('sq-r.png', dpi=300)
    # plt.show()





sq  = './SQ/'
er4 = '../../ER/ER4/z-idn/'
ba4 = '../../BA/BA4/z-idn/'


files = [
    sq +'r-evol-complete/output.result',
]

plot_data(files, col=0, colors=colors, labels=labels, markers=markers)
