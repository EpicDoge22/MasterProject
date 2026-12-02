import os

import numpy as np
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

files = ['../Catalogues/LRGCatalogues/HoffmanSelectionRedOnly_GalsimCatalogue_sigma=5_LRG_High.dat',
         '../Catalogues/LRGCatalogues/HoffmanSelectionRedOnly_GalsimCatalogue_sigma=5_LRG_Mid.dat',
         '../Catalogues/LRGCatalogues/HoffmanSelectionRedOnly_GalsimCatalogue_sigma=5_LRG_Low.dat'
         ]

fig, ax = plt.subplots(1, 3, figsize=(12, 6), constrained_layout=True)
title = ['High', 'Mid', 'Low']

for i, file in enumerate(files):
    df = pd.read_csv(file, delimiter='\t')
    print(title[i])
    print(len(df))
    print(min(df['M_r']))
    print(max(df['M_r']))
    print("  ")

    # if i == 2:
#     #     eps = np.sqrt(df['eps1_gal'] ** 2 + df['eps2_gal_x'] ** 2)
#     #     sc = ax[i].scatter(df['mag_z_galsim_x'], df['mag_z_fibre_x'], c=eps,
#     #                        cmap='inferno', s=0.01)
#
#     # else:
#     eps = np.sqrt(df['eps1_gal'] ** 2 + df['eps2_gal'] ** 2)
#     sc = ax[i].scatter(df['mag_z_galsim'], df['mag_z_fibre'], c=eps,
#                        cmap='inferno', s=0.01)
#
#     ax[i].plot([16, 27], [21.6, 21.6], linestyle='--', color='k')
#
#     cbar = fig.colorbar(sc, ax=ax[i], shrink=0.5)
#     cbar.set_label('Estimated Polarisation')
#
#     ax[i].set_xlabel('mag-z')
#     ax[i].set_box_aspect(1)
#     ax[i].set_ylim(ymin=17, ymax=26)
#     ax[i].set_xlim(xmin=16, xmax=26)
#     ax[i].set_title(title[i])
#
# ax[0].set_ylabel(r'mag-z$_\mathrm{fibre}$')

# plt.show()
