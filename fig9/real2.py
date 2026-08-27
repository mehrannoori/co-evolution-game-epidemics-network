import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, AutoMinorLocator, MaxNLocator
from mpl_toolkits.axes_grid1 import Divider, Size
import networkx as nx
from matplotlib.lines import Line2D

plt.rcParams['font.size'] = 16
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['mathtext.fontset'] = 'cm'
plt.rcParams['axes.labelsize'] = 18
plt.rcParams['lines.linewidth'] = 1
plt.rcParams['lines.markeredgewidth'] = 1
plt.rcParams['lines.markersize'] = 5
plt.rcParams['lines.markerfacecolor'] = 'none'

# plt.subplots_adjust(wspace=0.4, hspace=0.4)

labels =  ['C',       'S',       'IC',      'ID',      'SC',      'SD']
colors =  ['blue', 'red', '#004d33', 'purple', 'darkorange', '#8000ff']
markers = ['s',       'o',       '^',        '>',      '<',       'v']

fig, ax = plt.subplots(3, 4, figsize=(12, 7))
a1 = ax[0][0]
a2 = ax[0][1]
a3 = ax[1][0]
a4 = ax[1][1]
a5 = ax[2][0]
a6 = ax[2][1]

b1 = ax[0][2]
b2 = ax[0][3]
b3 = ax[1][2]
b4 = ax[1][3]
b5 = ax[2][2]
b6 = ax[2][3]

# c1 = ax[0][4]
# c2 = ax[0][5]
# c3 = ax[1][4]
# c4 = ax[1][5]
# c5 = ax[2][4]
# c6 = ax[2][5]

# --- A group ---
def A():
    filename = './REAL/highschool-network/data/friendship.adj'
    adjmtx = np.loadtxt(filename, dtype=int, delimiter=',')
    size = np.shape(adjmtx)[0]
    list_degree = adjmtx.sum(axis=1)
    avrg_degree = list_degree.mean()
    max_degree = list_degree.max()
    # histogram
    hist, bin_edges = np.histogram(list_degree, bins=10, density=True)
    a1.bar(bin_edges[:-1], hist, width=np.diff(bin_edges), align='edge', edgecolor='black', color='green')
    a1.set_xlabel(r'$k$')
    a1.set_ylabel(r'$P(k)$')
    a1.set_title(r'$Degree Distribution$', fontsize=14)
    a1.set_xlim(0, 20)
    a1.xaxis.set_minor_locator(AutoMinorLocator(4))
    a1.yaxis.set_minor_locator(AutoMinorLocator(4))
    # a1.set_xticks([1, 3, 5])
    # a1.set_xlim([0.75, 5.25])
    a1.set_ylim([0, 0.2])
    # a1.set_yticks([0, 0.5, 1])
    a1.tick_params(axis='both', direction='in', which='major', length=9)
    a1.tick_params(axis='both', direction='in', which='minor', length=5)
    a1.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=True)
    # a1.text(0.05, 0.95, '(a1)', transform=a1.transAxes, fontsize=16, fontweight='bold', va='top', color='black')
    # draw
    G = nx.from_numpy_array(adjmtx)
    pos = nx.kamada_kawai_layout(G)
    random_colors = np.random.rand(size, 3)
    node_sizes = [(s*100)/max_degree for s in list_degree]
    nx.draw(G, 
            pos=pos, 
            ax=a2, 
            with_labels=False, 
            node_color=random_colors, 
            edge_color='black', 
            node_size=node_sizes, 
            width=0.5, 
            edgecolors='black', 
            # linewidths=1.5, 
            alpha=0.9)
    a2.set_title('N=%d   %s=%.2f'%(size, r'$\langle k\rangle$', avrg_degree) , fontsize=14)
    # a2.text(0, 1, '(a2)', transform=a2.transAxes, fontsize=16, fontweight='bold', va='top', color='black')

    # r-C
    path = './REAL/highschool-network/single/'
    rci = path+'r-evol-lowsteps/nonzero.txt'
    rc0 = path+'r-evol-lowsteps/zero_c.txt'
    ri0 = path+'r-evol-lowsteps/zero_i.txt'
    pgg = path+'pgg/nonzero.txt'
    data_rci = np.loadtxt(rci, dtype=float, comments='#', delimiter=',').transpose()
    data_rc0 = np.loadtxt(rc0, dtype=float, comments='#', delimiter=',').transpose()
    data_ri0 = np.loadtxt(ri0, dtype=float, comments='#', delimiter=',').transpose()
    data_pgg = np.loadtxt(pgg, dtype=float, comments='#', delimiter=',').transpose()
    a3.plot(data_rci[0]/(6.06+1), data_rci[1], linestyle='none', marker='.', color='blue', linewidth=2)
    a3.plot(data_rc0[0]/(6.06+1), data_rc0[1], linestyle='none', marker='.', color='blue', linewidth=2)
    a3.plot(data_pgg[0][::3]/(6.06+1), data_pgg[1][::3], linestyle='-', color='k', linewidth=1.5)

    a3.set_xlabel(r"$r'$")
    a3.set_ylabel(r'$\rho_C$')
    loc0='lower right'
        # ax_0.legend(frameon=False, fontsize=10)
    a3.xaxis.set_minor_locator(AutoMinorLocator(4))
    a3.yaxis.set_minor_locator(AutoMinorLocator(4))
    a3.set_xticks([0, 1])
    a3.set_xlim([0, 1])
    a3.set_ylim([-0.05, 1.])
    a3.set_yticks([0, 0.5, 1])
    a3.tick_params(axis='both', direction='in', which='major', length=9)
    a3.tick_params(axis='both', direction='in', which='minor', length=5)
    a3.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=True)
    # a3.text(0.05, 0.95, '(a3)', transform=a3.transAxes, fontsize=16, fontweight='bold', va='top', color='black')

    # r-I
    a4.plot(data_rci[0]/(6.06+1), data_rci[2], linestyle='none', marker='.', color='red', linewidth=1)
    a4.plot(data_ri0[0][::3]/(6.06+1), data_ri0[1][::3]/(6.06+1), linestyle='none', marker='.', color='red', linewidth=2)
    a4.set_xlabel(r"$r'$")
    a4.set_ylabel(r'$\rho_I$')
    # ax_5.yaxis.set_label_position("left")
    loc0='upper right'
    # a4.legend(frameon=False, fontsize=20, loc=loc0)
    a4.xaxis.set_minor_locator(AutoMinorLocator(4))
    a4.yaxis.set_minor_locator(AutoMinorLocator(5))
    a4.set_xticks([0, 1])
    a4.set_xlim([0, 1])
    a4.set_ylim([-0.02, .5])
    a4.set_yticks([0, 0.25, 0.5])
    a4.tick_params(axis='both', direction='in', which='major', length=9)
    a4.tick_params(axis='both', direction='in', which='minor', length=4)
    a4.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    # a4.text(0.05, 0.95, '(a4)', transform=a4.transAxes, fontsize=16, fontweight='bold', va='top', color='black')

    # a0-C
    path = './REAL/highschool-network/single/'
    a0ci = path+'a0-evol-lowsteps/nonzero.txt'
    a0c0 = path+'a0-evol-lowsteps/zero_c.txt'
    a0i0 = path+'a0-evol-lowsteps/zero_i.txt'
    sis = path +'sis/nonzero.txt'
    data_a0ci = np.loadtxt(a0ci, dtype=float, comments='#', delimiter=',').transpose()
    data_a0c0 = np.loadtxt(a0c0, dtype=float, comments='#', delimiter=',').transpose()
    data_a0i0 = np.loadtxt(a0i0, dtype=float, comments='#', delimiter=',').transpose()
    data_sis = np.loadtxt(sis, dtype=float, comments='#', delimiter=',').transpose()
    a5.plot(data_a0ci[0], data_a0ci[1], linestyle='none', marker='.' , color='blue', linewidth=2)
    a5.plot(data_a0c0[0][::3], data_a0c0[1][::3], linestyle='none', marker='.' , color='blue', linewidth=2)
    a5.set_xlabel(r'$\alpha_0$', rotation=0, labelpad=-5)
    a5.set_ylabel(r'$\rho_C$')
    loc0='lower right'
    # a5.legend(frameon=False, fontsize=24)
    a5.xaxis.set_minor_locator(AutoMinorLocator(4))
    a5.yaxis.set_minor_locator(AutoMinorLocator(4))
    a5.set_xticks([0, 1])
    a5.set_xlim([0., 1])
    a5.set_ylim([-0.05, 0.8])
    a5.set_yticks([0, 0.4, 0.8])
    a5.tick_params(axis='both', direction='in', which='major', length=9)
    a5.tick_params(axis='both', direction='in', which='minor', length=5)
    a5.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=True)
    # a5.text(0.05, 0.95, '(a5)', transform=a5.transAxes, fontsize=16, fontweight='bold', va='top', color='black')

    # a0-I
    a6.plot(data_a0ci[0], data_a0ci[2], linestyle='none', marker='.', color='red', linewidth=2)
    a6.plot(data_a0i0[0][::3], data_a0i0[1][::3], linestyle='none', marker='.', color='red', linewidth=2)
    a6.plot(data_sis[0], data_sis[2], linestyle='-', color='k', linewidth=1.5)
    a6.set_xlabel(r'$\alpha_0$', rotation=0, labelpad=-5)
    a6.set_ylabel(r'$\rho_I$')
    # a6.yaxis.set_label_position("left")
    loc0='upper right'
    # a6.legend(frameon=False, fontsize=20, loc=loc0)
    a6.xaxis.set_minor_locator(AutoMinorLocator(4))
    a6.yaxis.set_minor_locator(AutoMinorLocator(5))
    a6.set_xticks([0, 1])
    a6.set_xlim([0, 1])
    a6.set_ylim([-0.05, 0.8])
    a6.set_yticks([0, 0.4, 0.8])
    a6.tick_params(axis='both', direction='in', which='major', length=9)
    a6.tick_params(axis='both', direction='in', which='minor', length=4)
    a6.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    # a6.text(0.05, 0.95, '(a6)', transform=a6.transAxes, fontsize=16, fontweight='bold', va='top', color='black')




# --- B group ---
def B():
    filename = './REAL/infect_dublin/static_from_networkrepository/dublin.adj'
    adjmtx = np.loadtxt(filename, dtype=int, delimiter=',')
    size = np.shape(adjmtx)[0]
    list_degree = adjmtx.sum(axis=1)
    avrg_degree = list_degree.mean()
    max_degree = list_degree.max()
    # histogram
    hist, bin_edges = np.histogram(list_degree, bins=10, density=True)
    b1.bar(bin_edges[:-1], hist, width=np.diff(bin_edges), align='edge', edgecolor='black', color='darkorange')
    b1.set_xlabel(r'$k$')
    b1.set_ylabel(r'$P(k)$')
    b1.set_title(r'$Degree Distribution$', fontsize=14)
    b1.set_xlim(0, 50)
    b1.xaxis.set_minor_locator(AutoMinorLocator(4))
    b1.yaxis.set_minor_locator(AutoMinorLocator(4))
    # b1.set_xticks([1, 3, 5])
    # b1.set_xlim([0.75, 5.25])
    b1.set_ylim([0, 0.1])
    # a1.set_yticks([0, 0.5, 1])
    b1.tick_params(axis='both', direction='in', which='major', length=9)
    b1.tick_params(axis='both', direction='in', which='minor', length=5)
    b1.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=True)
    # b1.text(0.05, 0.95, '(b1)', transform=b1.transAxes, fontsize=16, fontweight='bold', va='top', color='black')
    # draw
    G = nx.from_numpy_array(adjmtx)
    pos = nx.kamada_kawai_layout(G)
    # pos = nx.spring_layout(G, seed=420)
    # pos = nx.spectral_layout(G)
    # Increase spacing
    scale_factor = 0.1
    for key in pos:
        pos[key] *= scale_factor
    random_colors = np.random.rand(size, 3)
    node_sizes = [(s*50)/max_degree for s in list_degree]
    nx.draw(G, 
            pos=pos, 
            ax=b2,
            with_labels=False, 
            node_color=random_colors, 
            edge_color='black', 
            node_size=node_sizes, 
            width=0.5, 
            edgecolors='black', 
            linewidths=0.3, 
            alpha=0.9)
    b2.set_title('N=%d   %s=%.2f'%(size, r'$\langle k\rangle$', avrg_degree) , fontsize=14)
    # b2.text(0, 1, '(b2)', transform=b2.transAxes, fontsize=16, fontweight='bold', va='top', color='black')

    # r-C
    path = './REAL/infect_dublin/'
    rci = path+'r-evol-lowsteps/nonzero.txt'
    rc0 = path+'r-evol-lowsteps/zero_c.txt'
    ri0 = path+'r-evol-lowsteps/zero_i.txt'
    pgg=path+'pgg/nonzero.txt'
    data_rci = np.loadtxt(rci, dtype=float, comments='#', delimiter=',').transpose()
    data_rc0 = np.loadtxt(rc0, dtype=float, comments='#', delimiter=',').transpose()
    data_ri0 = np.loadtxt(ri0, dtype=float, comments='#', delimiter=',').transpose()
    data_pgg = np.loadtxt(pgg, dtype=float, comments='#', delimiter=',').transpose()
    b3.plot(data_rci[0]/(13.49+1), data_rci[1], linestyle='none', marker='.', color='blue', linewidth=2)
    b3.plot(data_rc0[0][::3]/(13.49+1), data_rc0[1][::3], linestyle='none', marker='.', color='blue', linewidth=2)
    b3.plot(data_pgg[0][::2]/(13.49+1), data_pgg[1][::2], linestyle='-', color='k', linewidth=1.5)
    b3.set_xlabel(r"$r'$")
    b3.set_ylabel(r'$\rho_C$')
    loc0='lower right'
        # ax_0.legend(frameon=False, fontsize=10)
    b3.xaxis.set_minor_locator(AutoMinorLocator(4))
    b3.yaxis.set_minor_locator(AutoMinorLocator(4))
    b3.set_xticks([0, 1])
    b3.set_xlim([0, 1])
    b3.set_ylim([-0.05, 1])
    b3.set_yticks([0, 0.5, 1])
    b3.tick_params(axis='both', direction='in', which='major', length=9)
    b3.tick_params(axis='both', direction='in', which='minor', length=5)
    b3.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=True)
    # b3.text(0.05, 0.95, '(b3)', transform=b3.transAxes, fontsize=16, fontweight='bold', va='top', color='black')

    # r-I
    b4.plot(data_rci[0]/(13.49+1), data_rci[2], linestyle='none', marker='.', color='red', linewidth=2)
    b4.plot(data_ri0[0][::5]/(13.49+1), data_ri0[1][::5], linestyle='none', marker='.', color='red', linewidth=2)
    b4.set_xlabel(r"$r'$")
    b4.set_ylabel(r'$\rho_I$')
    # ax_5.yaxis.set_label_position("left")
    loc0='upper right'
    # b4.legend(frameon=False, fontsize=20, loc=loc0)
    b4.xaxis.set_minor_locator(AutoMinorLocator(4))
    b4.yaxis.set_minor_locator(AutoMinorLocator(5))
    b4.set_xticks([0, 1])
    b4.set_xlim([0, 1])
    b4.set_ylim([-0.02, .5])
    b4.set_yticks([0, 0.25, 0.5])
    b4.tick_params(axis='both', direction='in', which='major', length=9)
    b4.tick_params(axis='both', direction='in', which='minor', length=4)
    b4.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    # b4.text(0.05, 0.95, '(b4)', transform=b4.transAxes, fontsize=16, fontweight='bold', va='top', color='black')

    # a0-C
    path = './REAL/infect_dublin/'
    a0ci = path+'a0-evol-lowsteps/nonzero.txt'
    a0c0 = path+'a0-evol-lowsteps/zero_c.txt'
    a0i0 = path+'a0-evol-lowsteps/zero_i.txt'
    sis = path+'sis/nonzero.txt'
    data_a0ci = np.loadtxt(a0ci, dtype=float, comments='#', delimiter=',').transpose()
    data_a0c0 = np.loadtxt(a0c0, dtype=float, comments='#', delimiter=',').transpose()
    data_a0i0 = np.loadtxt(a0i0, dtype=float, comments='#', delimiter=',').transpose()
    data_sis = np.loadtxt(sis, dtype=float, comments='#', delimiter=',').transpose()
    b5.plot(data_a0ci[0], data_a0ci[1], linestyle='none', marker='.', color='blue', linewidth=2)
    b5.plot(data_a0c0[0][::3], data_a0c0[1][::3], linestyle='none', marker='.', color='blue', linewidth=2)
    b5.set_xlabel(r'$\alpha_0$', rotation=0, labelpad=-5)
    b5.set_ylabel(r'$\rho_C$')
    loc0='lower right'
    # b5.legend(frameon=False, fontsize=24)
    b5.xaxis.set_minor_locator(AutoMinorLocator(4))
    b5.yaxis.set_minor_locator(AutoMinorLocator(4))
    b5.set_xticks([0, 1])
    b5.set_xlim([0, 1])
    b5.set_ylim([-0.05, 0.8])
    b5.set_yticks([0, 0.4, 0.8])
    b5.tick_params(axis='both', direction='in', which='major', length=9)
    b5.tick_params(axis='both', direction='in', which='minor', length=5)
    b5.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labeltop=False, labelbottom=True)
    # b5.text(0.05, 0.95, '(b5)', transform=b5.transAxes, fontsize=16, fontweight='bold', va='top', color='black')

    # a0-I
    b6.plot(data_a0ci[0], data_a0ci[2], linestyle='none', marker='.', color='red', linewidth=2)
    b6.plot(data_a0i0[0][::3], data_a0i0[1][::3], linestyle='none', marker='.', color='red', linewidth=2)
    b6.plot(data_sis[0], data_sis[2], linestyle='-', marker='none', color='k', linewidth=1.5)
    b6.set_xlabel(r'$\alpha_0$', rotation=0, labelpad=-5)
    b6.set_ylabel(r'$\rho_I$')
    # b6.yaxis.set_label_position("left")
    loc0='upper right'
    # b6.legend(frameon=False, fontsize=20, loc=loc0)
    b6.xaxis.set_minor_locator(AutoMinorLocator(4))
    b6.yaxis.set_minor_locator(AutoMinorLocator(5))
    b6.set_xticks([0, 1])
    b6.set_xlim([0, 1])
    b6.set_ylim([-0.02, 0.8])
    b6.set_yticks([0, 0.35, 0.7])
    b6.tick_params(axis='both', direction='in', which='major', length=9)
    b6.tick_params(axis='both', direction='in', which='minor', length=4)
    b6.tick_params(axis='both', which='both', bottom=True, top=True, left=True, right=True, labelleft=True, labelright=False, labeltop=False, labelbottom=True)
    # b6.text(0.05, 0.95, '(b6)', transform=b6.transAxes, fontsize=16, fontweight='bold', va='top', color='black')

A()
B()
# C()


bbox = b1.get_position()
x = bbox.x0  # left edge of this column group
line = Line2D([x-0.03, x-0.03], [0, 1], transform=fig.transFigure, color='black', linewidth=1)
fig.add_artist(line)
fig.suptitle('(a)                                                                                    (b)')

# bbox2 = c1.get_position()
# x2 = bbox2.x0  # left edge of this column group
# line2 = Line2D([x2+0.01, x2+0.01], [0, 1], transform=fig.transFigure, color='black', linewidth=1)
# fig.add_artist(line2)


plt.tight_layout()
plt.savefig('real2.png', dpi=300)
plt.show()
