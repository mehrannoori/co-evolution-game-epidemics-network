import numpy as np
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
colors =  ['blue', 'red', 'purple', '#004d33', 'magenta', '#8000ff']
markers = ['s',       '^',        '>',      '<',       'o',       'v']

x_range=np.arange(1, 10.1, 1)
y_range=np.arange(0, 1.1, 0.1)


def plot_data(files, col, colors, labels, markers):
    all_data = []
    for file in files:
        all_data.append(np.loadtxt(file, dtype=float, comments='#', delimiter=',').transpose())

    fig, ax = plt.subplots(1, 2, figsize=(12,4))

    # Rho_C
    col = 1
    ax[0].plot(all_data[0][0][:], all_data[0][col][:], marker=markers[0], linestyle='-', color=colors[0], label=r'$ci=2$')
    # zeros = [[], []]
    # for i in range(len(all_data[0][3])):
    #     if all_data[0][3][i] != 0:
    #         zeros[0].append(all_data[0][0][i])
    #         zeros[1].append(0)
    # ax[0].plot(zeros[0], zeros[1], marker=markers[0], linestyle='-', color=colors[0], markerfacecolor=colors[0])
    # ax[0].plot(all_data[0][0], all_data[0][3]/36, marker='o', linestyle='-', color='k')
    #
    ax[0].plot(all_data[1][0][:], all_data[1][col][:], marker=markers[1], linestyle='-', color=colors[1], label=r'$ci=2.5$')
    # zeros = [[], []]
    # for i in range(len(all_data[1][3])):
    #     if all_data[1][3][i] != 0:
    #         zeros[0].append(all_data[1][0][i])
    #         zeros[1].append(0)
    # ax[0].plot(zeros[0], zeros[1], marker=markers[0], linestyle='-', color=colors[1], markerfacecolor=colors[0])
    # ax[0].plot(all_data[1][0], all_data[1][3]/36, marker='o', linestyle='-', color='k')
    #
    ax[0].plot(all_data[2][0][:], all_data[2][col][:], marker=markers[2], linestyle='-', color=colors[2], label=r'$ci=3$')
    # zeros = [[], []]
    # for i in range(len(all_data[2][3])):
    #     if all_data[2][3][i] != 0:
    #         zeros[0].append(all_data[2][0][i])
    #         zeros[1].append(0)
    # ax[0].plot(zeros[0], zeros[1], marker=markers[0], linestyle='-', color=colors[2], markerfacecolor=colors[0])
    # ax[0].plot(all_data[2][0], all_data[2][3]/36, marker='o', linestyle='-', color='k')

    ax[0].plot(all_data[3][0][:], all_data[3][col][:], marker=markers[3], linestyle='-', color=colors[3], label=r'$ci=3.5$')


    ax[0].plot(all_data[4][0][:], all_data[4][col][:], marker=markers[4], linestyle='-', color=colors[4], label=r'$ci=4$')


    # Rho_I
    col = 2
    ax[1].plot(all_data[0][0][:], all_data[0][col][:], marker=markers[0], linestyle='-', color=colors[0], label=r'$ci=2$')
    # zeros = [[], []]
    # for i in range(len(all_data[0][4])):
    #     if all_data[0][4][i] != 0:
    #         zeros[0].append(all_data[0][0][i])
    #         zeros[1].append(0)
    # ax[1].plot(zeros[0], zeros[1], marker=markers[0], markerfacecolor=colors[0], linestyle='-', color=colors[0])
    # ax[1].plot(all_data[0][0], all_data[0][4]/36, marker='o', linestyle='-', color='k')
    # ax[1].plot(all_data[0][0], all_data[0][5], color='tab:orange', marker='.')
    #
    ax[1].plot(all_data[1][0][:], all_data[1][col][:], marker=markers[1], linestyle='-', color=colors[1], label=r'$ci=2.5$')
    # zeros = [[], []]
    # for i in range(len(all_data[1][4])):
    #     if all_data[1][4][i] != 0:
    #         zeros[0].append(all_data[1][0][i])
    #         zeros[1].append(0)
    # ax[1].plot(zeros[0], zeros[1], marker=markers[0], markerfacecolor=colors[0], linestyle='-', color=colors[0])
    # ax[1].plot(all_data[1][0], all_data[1][4]/36, marker='o', linestyle='-', color='k')
    # ax[1].plot(all_data[1][0], all_data[1][5], color='tab:orange', marker='.')
    #
    ax[1].plot(all_data[2][0][:], all_data[2][col][:], marker=markers[2], linestyle='-', color=colors[2], label=r'$ci=3$')
    # zeros = [[], []]
    # for i in range(len(all_data[2][4])):
    #     if all_data[2][4][i] != 0:
    #         zeros[0].append(all_data[2][0][i])
    #         zeros[1].append(0)
    # ax[1].plot(zeros[0], zeros[1], marker=markers[0], markerfacecolor=colors[0], linestyle='-', color=colors[0])
    # ax[1].plot(all_data[2][0], all_data[2][4]/36, marker='o', linestyle='-', color='k')
    # ax[1].plot(all_data[2][0], all_data[2][5], color='tab:orange', marker='.')

    ax[1].plot(all_data[3][0][:], all_data[3][col][:], marker=markers[3], linestyle='-', color=colors[3], label=r'$ci=3.5$')

    ax[1].plot(all_data[4][0][:], all_data[4][col][:], marker=markers[4], linestyle='-', color=colors[4], label=r'$ci=4$')


    
    ax[0].set_xlabel(r'$r$')
    ax[0].set_ylabel(r'$\mathbf{\rho_C}$')
    ax[0].grid(False)
    #plt.xticks(x_range)
    #plt.yticks(y_range)
    ax[0].legend(frameon=False)
    ax[0].xaxis.set_minor_locator(AutoMinorLocator(4))
    ax[0].yaxis.set_minor_locator(AutoMinorLocator(5))
    #ax.xaxis.set_major_locator(MaxNLocator(nbins=10))
    ax[0].yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax[0].tick_params(axis='both', direction='in', which='major', length=5)
    ax[0].tick_params(axis='both', direction='in', which='minor', length=2)
    ax[0].tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True)
    #ax.ticklabel_format(axis='x', style='sci', scilimits=(0,0), useMathText=True)
    # ax[0].set_xlim([1,4])
    ax[0].set_title('(a)')
    #plt.xlim([0.0005,0.002])
    #plt.ylim([-0.1,1.1])
    #plt.ylim([-0.01,0.4501])

    ax[1].set_xlabel(r'$r$')
    ax[1].set_ylabel(r'$\mathbf{\rho_I}$')
    ax[1].grid(False)
    #plt.xticks(x_range)
    #plt.yticks(y_range)
    ax[1].legend(frameon=False)
    ax[1].xaxis.set_minor_locator(AutoMinorLocator(4))
    ax[1].yaxis.set_minor_locator(AutoMinorLocator(5))
    #ax.xaxis.set_major_locator(MaxNLocator(nbins=10))
    ax[1].yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax[1].tick_params(axis='both', direction='in', which='major', length=5)
    ax[1].tick_params(axis='both', direction='in', which='minor', length=2)
    ax[1].tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True)
    #ax.ticklabel_format(axis='x', style='sci', scilimits=(0,0), useMathText=True)
    #plt.xlim([-0.0001,0.004])
    #plt.xlim([0.0005,0.002])
    #plt.ylim([-0.1,1.1])
    #plt.ylim([-0.01,0.4501])
    # ax[1].set_xlim([1,4])
    ax[1].set_title('(b)')

    fig.subplots_adjust(left=0.1, right=0.95, bottom=0.18, wspace=0.25)
    

    plt.savefig("er4-r-ci.png", dpi=300)
    plt.show()

    

files = ['./r-ci-evol/ci-2/output.result', './r-ci-evol/ci-2.5/output.result', './r-ci-evol/ci-3/output.result', './r-ci-evol/ci-3.5/output.result', './r-ci-evol/ci-4/output.result']
#files = ['./r_1/nonzero.txt', './r_1/zero_i.txt', './r_2/nonzero.txt', './r_2/zero_i.txt']
plot_data(files, col=1, colors=colors, labels=labels, markers=markers)
