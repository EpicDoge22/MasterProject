import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.size": 14,  # Default font size
    "axes.titlesize": 16,  # Title
    "axes.labelsize": 16,  # X and Y labels
    "xtick.labelsize": 12,  # X tick labels
    "ytick.labelsize": 12,  # Y tick labels
    "legend.fontsize": 14,
    "figure.titlesize": 22
})

luminosities = ['High', 'Mid', 'Low']
colours = ["black", "blue", "red"]
linestyles = ['-', '--', ":", "-.", ":", "None"]
sigmas = [' ', '1', '5', '10']

fig, ax = plt.subplots(1, 2, figsize=(15, 10))

for i, lum in enumerate(luminosities):
    path = f"../Alignments/CorrelationFiles/PaviotSelectionRedOnly_{lum}Luminosities.fits"
    # path2 = f"../Alignments/CorrelationFiles/HoffmanSelectionRedOnly_sigma=5_{lum}.dat"

    df = pd.read_csv(path, delimiter='\t')
    # df2 = pd.read_csv(path2, delimiter='\t')

    ax[0].errorbar(x=df['rp'],y=df['wgp'], yerr=df['wgp_err'],  label=f"{lum} Luminosity", color=colours[i])
    # ax[0, i].errorbar(x=df2['rp'],y=df2['wgp'], yerr=df2['wgp_err'],  label=r"$\sigma=5$", color=colours[i],
    #                   linestyle="--")
    ax[0].plot([0, 65], [0, 0], linestyle='--', color='black')
    ax[0].set_xscale('log')
    # ax[0].set_xticklabels([])
    ax[0].set_title(f"{lum} Luminosity")
    ax[0].set_box_aspect(1)
    ax[0].grid()
    ax[0].set_ylim(ymin=-0.01, ymax=0.55)
    ax[0].set_xlim(xmin=0, xmax=65)

    ax[1].errorbar(x=df['rp'], y=-df['wgx'],yerr=df['wgx_err'], color=colours[i])
    # ax[1, i].errorbar(x=df2['rp'],y=df2['wgx'], yerr=df2['wgx_err'],  color=colours[i], linestyle="--")
    ax[1].plot([0, 65], [0, 0], linestyle='--', color='black')
    ax[1].set_xscale('log')
    ax[1].set_box_aspect(1)
    ax[1].grid()
    ax[1].set_ylim(ymin=-0.1, ymax=0.15)
    ax[1].set_xlim(xmin=0, xmax=65)

ax[0].set_ylabel(r'Error w$_\mathrm{g+}$ [Mpc h$^{-1}$]')
ax[1].set_ylabel(r'Error w$_\mathrm{g \times}$ [Mpc h$^{-1}$]')

ax[0].set_xlabel(r'r$_p$ [Mpc h$^{-1}$]')
ax[1].set_xlabel(r'r$_p$ [Mpc h$^{-1}$]')
# ax[1, 2].set_xlabel(r'r$_p$ [Mpc h$^{-1}$]')

# ax[1].set_yticklabels([])
# ax[0, 2].set_yticklabels([])
# ax[1, 1].set_yticklabels([])
# ax[1, 2].set_yticklabels([])

ax[0].legend()

plt.tight_layout()
plt.show()

# save_path = "../../ReportFigures/CorrelationsPaviotSelection.pdf"
# fig.savefig(save_path, bbox_inches='tight', pad_inches=0)

# fig, ax = plt.subplots(2, 3, figsize=(12, 8))
#
# for i, lum in enumerate(luminosities):
#
#     for j, sigma in enumerate(sigmas):
#
#         if sigma=='1' or sigma=='10':
#             continue
#
#         if sigma == ' ':
#             path = f"../Alignments/CorrelationFiles/HoffmanSelectionRedOnly_GalsimCatalogue_LRG_{lum}.dat"
#             lbl = "Baseline"
#         else:
#             path = f"../Alignments/CorrelationFiles/HoffmanSelectionRedOnly_GalsimCatalogue_sigma={sigma}_LRG_{lum}.dat"
#             lbl = rf"$\sigma={sigma}$"
#
#         df = pd.read_csv(path, delimiter='\t')
#
#         ax[0, i].errorbar(x=df['rp'], y=df['wgp'], yerr=df['wgp_err'], linestyle=linestyles[j], color=colours[i],
#                           label=lbl)
#         ax[0, i].plot([0,65], [0,0], color='black', linestyle='--')
#         ax[0, i].set_title(f"{lum} Luminosity")
#         ax[0, i].grid(True)
#         ax[0, i].set_xscale('log')
#         ax[0, i].set_xticklabels([])
#         ax[0, i].set_ylim(ymin=-1, ymax=1.8)
#         ax[0, i].set_xlim(xmin=0, xmax=65)
#         ax[0, i].set_box_aspect(1)
#
#         ax[1, i].errorbar(x=df['rp'], y=-df['wgx'], yerr=df['wgx_err'], linestyle=linestyles[j], color=colours[i])
#         ax[1, i].plot([0, 65], [0, 0], color='black', linestyle='--')
#         ax[1, i].grid(True)
#         ax[1, i].set_xscale('log')
#         ax[1, i].set_ylim(ymin=-1.30, ymax=0.85)
#         ax[1, i].set_xlim(xmin=0, xmax=65)
#         ax[1, i].set_xlabel(r"r$_p$ [Mpc h$^{-1}$]")
#         ax[1, i].set_box_aspect(1)
#
#         ax[0, i].set_yticks([-0.5, 0.0, 0.5, 1.0, 1.5])
#         ax[1, i].set_yticks([-1.25, -1.0, -0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75])
#
# ax[0, 0].set_ylabel(r'w$_\mathrm{g+}$ [Mpc h$^{-1}$]')
# ax[1, 0].set_ylabel(r'w$_\mathrm{g\times}$ [Mpc h$^{-1}$]')
#
# ax[0, 1].set_yticklabels([])
# ax[0, 2].set_yticklabels([])
# ax[1, 1].set_yticklabels([])
# ax[1, 2].set_yticklabels([])
#
# ax[0, 0].legend(loc='upper right', ncols=1)#, bbox_to_anchor=(1.6, 1.3))
#
# # plt.tight_layout()
# plt.subplots_adjust(wspace=0.05, hspace=0.05)
# plt.show()
#
# save_path = "../../ReportFigures/CorrelationsRed_HoffmanSelection_Galsim_LRG.pdf"
# fig.savefig(save_path, bbox_inches='tight', pad_inches=0)
