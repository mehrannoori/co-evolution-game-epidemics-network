import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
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
colors =  ['blue', 'red', '#004d33', 'purple', 'darkorange', '#8000ff']
markers = ['s',       'o',       '^',        '>',      '<',       'v']


def plot_data(files, col, colors, labels, markers):
    all_data = []
    for file in files:
        all_data.append(np.loadtxt(file, dtype=float, comments='#', delimiter=',').transpose())

    # fig, ax = plt.subplots(2, 2, figsize=(11, 8), constrained_layout=True)
    # fig.text(0.5, 0.04, r'$r$', ha='center', fontsize=40)
    # fig.text(0.04, 0.5, r'$\rho_C$'+'\t', va='center', fontsize=40)
    fig = plt.figure(figsize=(12, 16), constrained_layout=True)
    gs = gridspec.GridSpec(6, 2, figure=fig, height_ratios=[2, 1, 1, 2, 1, 1])

    ax_c_r = fig.add_subplot(gs[0, 0])
    ax_i_r = fig.add_subplot(gs[0, 1])
    ax_hist_c_r = fig.add_subplot(gs[1, 0])
    ax_hist_i_r = fig.add_subplot(gs[1, 1])
    ax_liftim_r = fig.add_subplot(gs[2, :])

    ax_c_a0 = fig.add_subplot(gs[3, 0])
    ax_i_a0 = fig.add_subplot(gs[3, 1])
    ax_hist_c_a0 = fig.add_subplot(gs[4, 0])
    ax_hist_i_a0 = fig.add_subplot(gs[4, 1])
    ax_liftim_a0 = fig.add_subplot(gs[5, :])

    #############################################################################################################
    #                                                  r                                                        #
    #############################################################################################################

    ##### ##### ##### r-C #### ##### #####
    #
    ax_c_r.plot(all_data[0][0][::2]/(4+1), all_data[0][1][::2], marker=markers[0], linestyle='none', markerfacecolor='none', color=colors[0], label=r'$\langle k\rangle=4$')
    zeros = [[], []]
    for i in range(len(all_data[0][3])):
        if all_data[0][3][i] != 0:
            zeros[0].append(all_data[0][0][i]/(4+1))
            zeros[1].append(0)   
    ax_c_r.plot(zeros[0][::3], zeros[1][::3], marker=markers[0], linestyle='-', color=colors[0])
    #
    ax_c_r.plot(all_data[2][0][::3]/(8+1), all_data[2][1][::3], marker=markers[2], linestyle='none', markerfacecolor='none', color=colors[2], label=r'$\langle k\rangle=8$')
    zeros = [[], []]
    for i in range(len(all_data[2][3])):
        if all_data[2][3][i] != 0:
            zeros[0].append(all_data[2][0][i]/(8+1))
            zeros[1].append(0)   
    ax_c_r.plot(zeros[0][::3], zeros[1][::3], marker=markers[2], linestyle='none', color=colors[2])
    #
    ax_c_r.plot(all_data[1][0][::3]/(6+1), all_data[1][1][::3], marker=markers[1], linestyle='none', markerfacecolor='none', color=colors[1], label=r'$\langle k\rangle=6$')
    zeros = [[], []]
    for i in range(len(all_data[1][3])):
        if all_data[1][3][i] != 0:
            zeros[0].append(all_data[1][0][i]/(6+1))
            zeros[1].append(0)   
    ax_c_r.plot(zeros[0][::3], zeros[1][::3], marker=markers[1], linestyle='none', color=colors[1])
    #
    # ax_c_r.set_xlabel(r'$r$')
    ax_c_r.set_ylabel(r'$\rho_C$')
    loc0='lower right'
    # ax_c_r.legend(frameon=False, fontsize=10)
    ax_c_r.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_c_r.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_c_r.set_xticks([0, 1])
    ax_c_r.set_xlim([0, 1])
    ax_c_r.set_ylim([-0.05, 1.05])
    ax_c_r.set_yticks([0, 0.5, 1])
    ax_c_r.tick_params(axis='both', direction='in', which='major', length=9)
    ax_c_r.tick_params(axis='both', direction='in', which='minor', length=5)
    ax_c_r.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=False)
    ax_c_r.text(0.05, 0.95, '(a)', transform=ax_c_r.transAxes, fontsize=30, fontweight='bold', va='top', color='black')

    ##### ##### ##### r-I #### ##### #####
    #
    ax_i_r.plot(all_data[0][0][::3]/(4+1), all_data[0][2][::3], marker=markers[0], linestyle='none', markerfacecolor='none', color=colors[0], label=r'$\langle k\rangle=4$')
    zeros = [[], []]
    for i in range(len(all_data[0][4])):
        if all_data[0][4][i] != 0:
            zeros[0].append(all_data[0][0][i]/(4+1))
            zeros[1].append(0)   
    ax_i_r.plot(zeros[0][::3], zeros[1][::3], marker=markers[0], linestyle='-', color=colors[0])
    #
    ax_i_r.plot(all_data[1][0][::3]/(6+1), all_data[1][2][::3], marker=markers[1], linestyle='none', markerfacecolor='none', color=colors[1], label=r'$\langle k\rangle=6$')
    zeros = [[], []]
    for i in range(len(all_data[1][4])):
        if all_data[1][4][i] != 0:
            zeros[0].append(all_data[1][0][i]/(6+1))
            zeros[1].append(0)   
    ax_i_r.plot(zeros[0][::3], zeros[1][::3], marker=markers[1], linestyle='none', color=colors[1])
    #
    ax_i_r.plot(all_data[2][0][::3]/(8+1), all_data[2][2][::3], marker=markers[2], linestyle='none', markerfacecolor='none', color=colors[2], label=r'$\langle k\rangle=8$')
    zeros = [[], []]
    for i in range(len(all_data[2][4])):
        if all_data[2][4][i] != 0:
            zeros[0].append(all_data[2][0][i]/(8+1))
            zeros[1].append(0)   
    ax_i_r.plot(zeros[0][::3], zeros[1][::3], marker=markers[2], linestyle='none', color=colors[2])
    #
    # ax_i_r.set_xlabel(r'$r$')
    ax_i_r.set_ylabel(r'$\rho_I$')
    loc0='lower right'
    ax_i_r.legend(frameon=False, fontsize=20)
    ax_i_r.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_i_r.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_i_r.set_xticks([0, 1])
    ax_i_r.set_xlim([0, 1])
    ax_i_r.set_ylim([-0.02, 0.52])
    ax_i_r.set_yticks([0, 0.25, 0.5])
    ax_i_r.tick_params(axis='both', direction='in', which='major', length=9)
    ax_i_r.tick_params(axis='both', direction='in', which='minor', length=5)
    ax_i_r.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=False)
    ax_i_r.text(0.05, 0.95, '(b)', transform=ax_i_r.transAxes, fontsize=30, fontweight='bold', va='top', color='black')

    ##### ##### ##### r-hist C #### ##### #####
    ax_hist_c_r.plot(all_data[0][0][::2]/(4+1), all_data[0][3][::2]/100., marker=markers[0], linestyle='-', markerfacecolor='none', color=colors[0], label=r'$\langle k\rangle=4$')
    ax_hist_c_r.plot(all_data[1][0][::2]/(6+1), all_data[1][3][::2]/100., marker=markers[1], linestyle='-', markerfacecolor='none', color=colors[1], label=r'$\langle k\rangle=6$')
    ax_hist_c_r.plot(all_data[2][0][::2]/(8+1), all_data[2][3][::2]/100., marker=markers[2], linestyle='-', markerfacecolor='none', color=colors[2], label=r'$\langle k\rangle=8$')
    ax_hist_c_r.set_xlabel(r"$r'$")
    ax_hist_c_r.set_ylabel(r'$n_{0C}$')
    loc0='lower right'
    # ax_hist_c_r.legend(frameon=False, fontsize=24)
    ax_hist_c_r.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_hist_c_r.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_hist_c_r.set_xticks([0, 0.5, 1])
    ax_hist_c_r.set_xlim([0, 1])
    ax_hist_c_r.set_ylim([-0.05, 1.05])
    ax_hist_c_r.set_yticks([0, 1])
    ax_hist_c_r.tick_params(axis='x', pad=10)
    ax_hist_c_r.tick_params(axis='both', direction='in', which='major', length=9)
    ax_hist_c_r.tick_params(axis='both', direction='in', which='minor', length=5)
    ax_hist_c_r.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=True)
    ax_hist_c_r.text(0.03, 0.95, '(c)', transform=ax_hist_c_r.transAxes, fontsize=30, fontweight='bold', va='top', color='black')
   

    ##### ##### ##### r-hist i #### ##### #####
    ax_hist_i_r.plot(all_data[0][0][::2]/(4+1), all_data[0][4][::2]/100, marker=markers[0], linestyle='-',markerfacecolor='none', color=colors[0], label=r'$\langle k\rangle=4$')
    ax_hist_i_r.plot(all_data[1][0][::2]/(6+1), all_data[1][4][::2]/100, marker=markers[1], linestyle='-',markerfacecolor='none', color=colors[1], label=r'$\langle k\rangle=4$')
    ax_hist_i_r.plot(all_data[2][0][::2]/(8+1), all_data[2][4][::2]/100, marker=markers[2], linestyle='-',markerfacecolor='none', color=colors[2], label=r'$\langle k\rangle=4$')
    ax_hist_i_r.set_xlabel(r"$r'$")
    ax_hist_i_r.set_ylabel(r'$n_{0I}$')
    # ax_hist_i_r.yaxis.set_label_position("left")
    loc0='upper right'
    # ax_hist_i_r.legend(frameon=False, fontsize=20, loc=loc0)
    ax_hist_i_r.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_hist_i_r.yaxis.set_minor_locator(AutoMinorLocator(5))
    ax_hist_i_r.set_xticks([0, 0.5, 1])
    ax_hist_i_r.set_xlim([0, 1])
    ax_hist_i_r.set_ylim([-0.05, 1.05])
    ax_hist_i_r.set_yticks([0, 1])
    ax_hist_i_r.tick_params(axis='x', pad=10)
    ax_hist_i_r.tick_params(axis='both', direction='in', which='major', length=9)
    ax_hist_i_r.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_hist_i_r.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    ax_hist_i_r.text(0.03, 0.95, '(d)', transform=ax_hist_i_r.transAxes, fontsize=30, fontweight='bold', va='top', color='black')
    

   ##### ##### ##### r life time  #### ##### #####
    ax_liftim_r.plot(all_data[0][0][::]/(4+1), all_data[0][5][::], marker=markers[0], linestyle='-',markerfacecolor='none', color=colors[0], label=r'$\langle k\rangle=4$')
    ax_liftim_r.plot(all_data[1][0][::]/(6+1), all_data[1][5][::], marker=markers[1], linestyle='-',markerfacecolor='none', color=colors[1], label=r'$\langle k\rangle=4$')
    ax_liftim_r.plot(all_data[2][0][::]/(8+1), all_data[2][5][::], marker=markers[2], linestyle='-',markerfacecolor='none', color=colors[2], label=r'$\langle k\rangle=4$')
    ax_liftim_r.set_xlabel(r"$r'$")
    ax_liftim_r.set_ylabel(r'$t^*$')
    # ax_liftim_r.yaxis.set_label_position("left")
    loc0='upper right'
    # ax_liftim_r.legend(frameon=False, fontsize=20, loc=loc0)
    ax_liftim_r.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_liftim_r.yaxis.set_minor_locator(AutoMinorLocator(5))
    ax_liftim_r.set_xticks([0, 0.5, 1])
    ax_liftim_r.set_xlim([0, 1])
    ax_liftim_r.set_ylim([-0.05, 1.05])
    ax_liftim_r.set_yticks([0, 1])
    ticks = ax_liftim_r.get_yticks()
    new_labels = [r"$10^6$" if t == 1 else f"{int(t)}" for t in ticks]
    ax_liftim_r.set_yticks(ticks)
    ax_liftim_r.set_yticklabels(new_labels)
    ax_liftim_r.tick_params(axis='x', pad=10)
    ax_liftim_r.tick_params(axis='both', direction='in', which='major', length=9)
    ax_liftim_r.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_liftim_r.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    ax_liftim_r.text(0.03, 0.87, '(e)', transform=ax_liftim_r.transAxes, fontsize=30, fontweight='bold', va='top', color='black')






    #############################################################################################################
    #                                                 a0                                                        #
    #############################################################################################################

    ##### ##### ##### a0-C #### ##### #####
    ax_c_a0.plot(all_data[3][0][::2], all_data[3][1][::2], marker=markers[0], linestyle='none', markerfacecolor='none', color=colors[0], label=r'$\langle k\rangle=4$')
    zeros = [[], []]
    for i in range(len(all_data[3][3])):
        if all_data[3][3][i] != 0:
            zeros[0].append(all_data[3][0][i])
            zeros[1].append(0)   
    ax_c_a0.plot(zeros[0][::2], zeros[1][::2], marker=markers[1], linestyle='none', color=colors[0])
    #
    ax_c_a0.plot(all_data[4][0][::2], all_data[4][1][::2], marker=markers[1], linestyle='none', markerfacecolor='none', color=colors[1], label=r'$\langle k\rangle=6$')
    zeros = [[], []]
    for i in range(len(all_data[4][3])):
        if all_data[4][3][i] != 0:
            zeros[0].append(all_data[4][0][i])
            zeros[1].append(0)   
    ax_c_a0.plot(zeros[0][::2], zeros[1][::2], marker=markers[2], linestyle='none', color=colors[2])
    #
    ax_c_a0.plot(all_data[5][0][::2], all_data[5][1][::2], marker=markers[2], linestyle='none', markerfacecolor='none', color=colors[2], label=r'$\langle k\rangle=8$')
    zeros = [[], []]
    for i in range(len(all_data[5][3])):
        if all_data[5][3][i] != 0:
            zeros[0].append(all_data[5][0][i])
            zeros[1].append(0)   
    ax_c_a0.plot(zeros[0][::2], zeros[1][::2], marker=markers[2], linestyle='none', color=colors[2])
    # ax_c_a0.set_xlabel(r'$r$')
    ax_c_a0.set_ylabel(r'$\rho_C$')
    loc0='lower right'
    # ax_c_a0.legend(frameon=False, fontsize=10)
    ax_c_a0.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_c_a0.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_c_a0.set_xticks([0 ,1])
    ax_c_a0.set_xlim([0, 1])
    ax_c_a0.set_ylim([-0.05, 1.05])
    ax_c_a0.set_yticks([0, 0.5, 1])
    ax_c_a0.tick_params(axis='both', direction='in', which='major', length=9)
    ax_c_a0.tick_params(axis='both', direction='in', which='minor', length=5)
    ax_c_a0.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=False)
    ax_c_a0.text(0.05, 0.95, '(a)', transform=ax_c_a0.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    ##### ##### ##### a0-i #### ##### #####
    # r-I
    ax_i_a0.plot(all_data[3][0][::2], all_data[3][2][::2], marker=markers[0], linestyle='none', markerfacecolor='none', color=colors[0], label=r'$\langle k\rangle=4$')
    zeros = [[], []]
    for i in range(len(all_data[3][4])):
        if all_data[3][4][i] != 0:
            zeros[0].append(all_data[3][0][i])
            zeros[1].append(0)   
    ax_i_a0.plot(zeros[0][::2], zeros[1][::2], marker=markers[0], linestyle='none', color=colors[0])
    #
    ax_i_a0.plot(all_data[4][0][::2], all_data[4][2][::2], marker=markers[1], linestyle='none', markerfacecolor='none', color=colors[1], label=r'$\langle k\rangle=6$')
    zeros = [[], []]
    for i in range(len(all_data[4][4])):
        if all_data[4][4][i] != 0:
            zeros[0].append(all_data[4][0][i])
            zeros[1].append(0)   
    ax_i_a0.plot(zeros[0][::2], zeros[1][::2], marker=markers[1], linestyle='none', color=colors[1])
    #
    ax_i_a0.plot(all_data[5][0][::2], all_data[5][2][::2], marker=markers[2], linestyle='none', markerfacecolor='none', color=colors[2], label=r'$\langle k\rangle=8$')
    zeros = [[], []]
    for i in range(len(all_data[5][4])):
        if all_data[5][4][i] != 0:
            zeros[0].append(all_data[5][0][i])
            zeros[1].append(0)   
    ax_i_a0.plot(zeros[0][::2], zeros[1][::2], marker=markers[2], linestyle='none', color=colors[2])
    #
    # ax_i_a0.set_xlabel(r'$r$')
    ax_i_a0.set_ylabel(r'$\rho_I$')
    # ax_i_a0.yaxis.set_label_position("left")
    loc0='upper right'
    ax_i_a0.legend(frameon=False, fontsize=20, loc=loc0)
    ax_i_a0.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_i_a0.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_i_a0.set_xticks([0, 1])
    ax_i_a0.set_xlim([0, 1])
    ax_i_a0.set_ylim([-0.03, 0.83])
    ax_i_a0.set_yticks([0, 0.4, 0.8])
    ax_i_a0.tick_params(axis='both', direction='in', which='major', length=9)
    ax_i_a0.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_i_a0.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=False)
    ax_i_a0.text(0.05, 0.95, '(b)', transform=ax_i_a0.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    ##### ##### ##### a0-hist c #### ##### #####
    # zero-C
    ax_hist_c_a0.plot(all_data[3][0][::2], all_data[3][3][::2]/100., marker=markers[0], linestyle='-', markerfacecolor='none', color=colors[0], label=r'$\langle k\rangle=4$')
    ax_hist_c_a0.plot(all_data[4][0][::2], all_data[4][3][::2]/100., marker=markers[1], linestyle='-', markerfacecolor='none', color=colors[1], label=r'$\langle k\rangle=6$')
    ax_hist_c_a0.plot(all_data[5][0][::2], all_data[5][3][::2]/100., marker=markers[2], linestyle='-', markerfacecolor='none', color=colors[2], label=r'$\langle k\rangle=8$')
    ax_hist_c_a0.set_xlabel(r'$\alpha_0$')
    ax_hist_c_a0.set_ylabel(r'$n_{0C}$')
    loc0='lower right'
    # ax_hist_c_a0.legend(frameon=False, fontsize=24)
    ax_hist_c_a0.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_hist_c_a0.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax_hist_c_a0.set_xticks([0, 0.5, 1])
    ax_hist_c_a0.set_xlim([0, 1])
    ax_hist_c_a0.set_ylim([-0.05, 1.05])
    ax_hist_c_a0.set_yticks([0, 1])
    ax_hist_c_a0.tick_params(axis='x', pad=10)
    ax_hist_c_a0.tick_params(axis='both', direction='in', which='major', length=9)
    ax_hist_c_a0.tick_params(axis='both', direction='in', which='minor', length=5)
    ax_hist_c_a0.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=True)
    ax_hist_c_a0.text(0.85, 0.87, '(c)', transform=ax_hist_c_a0.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    ##### ##### ##### a0-hist i #### ##### #####
    ax_hist_i_a0.plot(all_data[3][0][::2], all_data[3][4][::2]/100, marker=markers[0], linestyle='-',markerfacecolor='none', color=colors[0], label=r'$\langle k\rangle=4$')
    ax_hist_i_a0.plot(all_data[4][0][::2], all_data[4][4][::2]/100, marker=markers[1], linestyle='-',markerfacecolor='none', color=colors[1], label=r'$\langle k\rangle=6$')
    ax_hist_i_a0.plot(all_data[5][0][::2], all_data[5][4][::2]/100, marker=markers[2], linestyle='-',markerfacecolor='none', color=colors[2], label=r'$\langle k\rangle=8$')
    ax_hist_i_a0.set_xlabel(r'$\alpha_0$')
    ax_hist_i_a0.set_ylabel(r'$n_{0I}$')
    # ax_hist_i_a0.yaxis.set_label_position("left")
    loc0='upper right'
    # ax_hist_i_a0.legend(frameon=False, fontsize=20, loc=loc0)
    ax_hist_i_a0.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_hist_i_a0.yaxis.set_minor_locator(AutoMinorLocator(5))
    ax_hist_i_a0.set_xticks([0, 0.5, 1])
    ax_hist_i_a0.set_xlim([0, 1])
    ax_hist_i_a0.set_ylim([-0.05, 1.05])
    ax_hist_i_a0.set_yticks([0, 1])
    ax_hist_i_a0.tick_params(axis='x', pad=10)
    ax_hist_i_a0.tick_params(axis='both', direction='in', which='major', length=9)
    ax_hist_i_a0.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_hist_i_a0.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    ax_hist_i_a0.text(0.85, 0.87, '(d)', transform=ax_hist_i_a0.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    ##### ##### ##### a0 life time #### ##### #####
    ax_liftim_a0.plot(all_data[3][0][::], all_data[3][5][::], marker=markers[0], linestyle='-',markerfacecolor='none', color=colors[0], label=r'$\langle k\rangle=4$')
    ax_liftim_a0.plot(all_data[4][0][::], all_data[4][5][::], marker=markers[1], linestyle='-',markerfacecolor='none', color=colors[1], label=r'$\langle k\rangle=6$')
    ax_liftim_a0.plot(all_data[5][0][::], all_data[5][5][::], marker=markers[2], linestyle='-',markerfacecolor='none', color=colors[2], label=r'$\langle k\rangle=8$')
    ax_liftim_a0.set_xlabel(r'$\alpha_0$')
    ax_liftim_a0.set_ylabel(r'$t^*$')
    # ax_liftim_a0.yaxis.set_label_position("left")
    loc0='upper right'
    # ax_liftim_a0.legend(frameon=False, fontsize=20, loc=loc0)
    ax_liftim_a0.xaxis.set_minor_locator(AutoMinorLocator(4))
    ax_liftim_a0.yaxis.set_minor_locator(AutoMinorLocator(5))
    ax_liftim_a0.set_xticks([0, 0.5, 1])
    ax_liftim_a0.set_xlim([0, 1])
    ax_liftim_a0.set_ylim([-0.05, 1.05])
    ax_liftim_a0.set_yticks([0, 1])
    ticks = ax_liftim_a0.get_yticks()
    new_labels = [r"$10^6$" if t == 1 else f"{int(t)}" for t in ticks]
    ax_liftim_a0.set_yticks(ticks)
    ax_liftim_a0.set_yticklabels(new_labels)
    ax_liftim_a0.tick_params(axis='x', pad=10)
    ax_liftim_a0.tick_params(axis='both', direction='in', which='major', length=9)
    ax_liftim_a0.tick_params(axis='both', direction='in', which='minor', length=4)
    ax_liftim_a0.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    ax_liftim_a0.text(0.01, 0.87, '(e)', transform=ax_liftim_a0.transAxes, fontsize=30, fontweight='bold', va='top', color='black')


    plt.savefig('er-diff-k-new.png', dpi=300)
    # plt.show()






er4 = './ER/ER4/'
er6 = './ER/ER6/'
er8 = './ER/ER8/'


files = [
    # r
    er4+'r-evol-complete/output.result',
    er6+'r-evol-complete/output.result',
    er8+'r-evol-complete/output.result',
    # a0
    er4+'a0-evol-complete/output.result',
    er6+'a0-evol-complete/output.result',
    er8+'a0-evol-complete/output.result',
]

plot_data(files, col=0, colors=colors, labels=labels, markers=markers)
