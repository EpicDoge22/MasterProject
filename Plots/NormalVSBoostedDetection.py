import os
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

plt.rcParams.update({
    "font.size": 14,  # Default font size
    "axes.titlesize": 16,  # Title
    "axes.labelsize": 16,  # X and Y labels
    "xtick.labelsize": 12,  # X tick labels
    "ytick.labelsize": 12,  # Y tick labels
    "legend.fontsize": 14,
    "figure.titlesize": 22
})

lums = ['High', "Mid", "Low"]

fig, ax = plt.subplots(4, 3, figsize=(8, 12))
for i, lum in enumerate(lums):
    path = f"../Catalogues/LRGCatalogues/HoffmanSelectionRedOnly_GalsimCatalogue_LRG_{lum}.dat"
    path2 = f"../Catalogues/LRGCatalogues/HoffmanSelectionRedOnly_GalsimCatalogue_sigma=5_LRG_{lum}.dat"

    path3 = f"../Catalogues/GalsimCatalogues/HoffmanSelectionRedOnly_GalsimCatalogue_{lum}.dat"
    path4 = f"../Catalogues/GalsimCatalogues/HoffmanSelectionRedOnly_GalsimCatalogue_sigma=5_{lum}.dat"

    df = pd.read_csv(path, delimiter='\t')
    df2 = pd.read_csv(path2, delimiter='\t')

    df3 = pd.read_csv(path3, delimiter='\t')
    df4 = pd.read_csv(path4, delimiter='\t')

    parameters = ['true_redshift_gal', 'mag_g_galsim', 'mag_r_galsim', 'mag_z_galsim']

    ax[0, i].hist(df[parameters[0]], histtype='step', bins=np.linspace(0, 0.5, 50), label='Baseline LRG', density=True)
    ax[0, i].hist(df2[parameters[0]], histtype='step', bins=np.linspace(0, 0.5, 50), label=r'$\sigma=5$ LRG',
                  linestyle='--', density=True)

    ax[0, i].hist(df3[parameters[0]], histtype='step', bins=np.linspace(0, 0.5, 50), label='Baseline', density=True)
    ax[0, i].hist(df4[parameters[0]], histtype='step', bins=np.linspace(0, 0.5, 50), label=r'$\sigma=5$',
                  linestyle='--', density=True)

    ax[0, i].set_title(lum)
    ax[0, i].set_xlabel('Redshift')
    ax[0, i].grid()
    ax[0, i].set_box_aspect(1)
    ax[0, i].set_ylim(ymin=0, ymax=7)
    ax[0, i].set_xlim(xmin=0, xmax=0.52)

    ax[1, i].hist(df[parameters[1]], histtype='step',
                  bins=np.linspace(min(df[parameters[1]]), max(df[parameters[1]]), 50),  density=True)
    ax[1, i].hist(df2[parameters[1]], histtype='step',
                  bins=np.linspace(min(df[parameters[1]]), max(df[parameters[1]]), 50),
                  linestyle='--', density=True)

    ax[1, i].hist(df3[parameters[1]], histtype='step',
                  bins=np.linspace(min(df3[parameters[1]]), max(df3[parameters[1]]), 50), density=True)
    ax[1, i].hist(df4[parameters[1]], histtype='step',
                  bins=np.linspace(min(df3[parameters[1]]), max(df3[parameters[1]]), 50),
                  linestyle='--', density=True)

    ax[1, i].grid()
    ax[1, i].set_box_aspect(1)
    ax[1, i].set_ylim(ymin=0, ymax=0.5)
    ax[1, i].set_xlabel('g-band')

    ax[2, i].hist(df[parameters[2]], histtype='step',
                  bins=np.linspace(min(df[parameters[2]]), max(df[parameters[2]]), 50), label='Baseline', density=True)
    ax[2, i].hist(df2[parameters[2]], histtype='step',
                  bins=np.linspace(min(df[parameters[2]]), max(df[parameters[2]]), 50), label=r'$\sigma=5$',
                  linestyle='--', density=True)

    ax[2, i].hist(df3[parameters[2]], histtype='step',
                  bins=np.linspace(min(df3[parameters[2]]), max(df3[parameters[2]]), 50), label='Baseline', density=True)
    ax[2, i].hist(df4[parameters[2]], histtype='step',
                  bins=np.linspace(min(df3[parameters[2]]), max(df3[parameters[2]]), 50), label=r'$\sigma=5$',
                  linestyle='--', density=True)

    ax[2, i].grid()
    ax[2, i].set_box_aspect(1)
    ax[2, i].set_ylim(ymin=0, ymax=0.6)
    ax[2, i].set_xlabel('r-band')

    ax[3, i].hist(df[parameters[3]], histtype='step',
                  bins=np.linspace(min(df[parameters[3]]), max(df[parameters[3]]), 50), label='Baseline', density=True)
    ax[3, i].hist(df2[parameters[3]], histtype='step',
                  bins=np.linspace(min(df[parameters[3]]), max(df[parameters[3]]), 50), label=r'$\sigma=5$',
                  linestyle='--', density=True)

    ax[3, i].hist(df3[parameters[3]], histtype='step',
                  bins=np.linspace(min(df3[parameters[3]]), max(df3[parameters[3]]), 50), label='Baseline', density=True)
    ax[3, i].hist(df4[parameters[3]], histtype='step',
                  bins=np.linspace(min(df3[parameters[3]]), max(df3[parameters[3]]), 50), label=r'$\sigma=5$',
                  linestyle='--', density=True)

    ax[3, i].grid()
    ax[3, i].set_box_aspect(1)
    ax[3, i].set_ylim(ymin=0, ymax=0.8)
    ax[3, i].set_xlabel('z-band')

ax[0, 0].legend(loc='upper center', bbox_to_anchor=(1.7, 1.5), ncol=4)

ax[1, 0].set_xlim(xmin=15, xmax=26)
ax[1, 1].set_xlim(xmin=16, xmax=27)
ax[1, 2].set_xlim(xmin=18, xmax=29)

ax[2, 0].set_xlim(xmin=15, xmax=24)
ax[2, 1].set_xlim(xmin=15, xmax=25.5)
ax[2, 2].set_xlim(xmin=16, xmax=26)

ax[3, 0].set_xlim(xmin=16, xmax=22)
ax[3, 1].set_xlim(xmin=15, xmax=25)
ax[3, 2].set_xlim(xmin=16, xmax=26)

ax[0, 1].set_yticklabels([])
ax[0, 2].set_yticklabels([])

ax[1, 1].set_yticklabels([])
ax[1, 2].set_yticklabels([])

ax[2, 1].set_yticklabels([])
ax[2, 2].set_yticklabels([])

ax[3, 1].set_yticklabels([])
ax[3, 2].set_yticklabels([])

ax[0,0].set_ylabel("Normalised Counts")
ax[1,0].set_ylabel("Normalised Counts")
ax[2,0].set_ylabel("Normalised Counts")
ax[3,0].set_ylabel("Normalised Counts")

# plt.tight_layout()
plt.show()

save_path = "../../ReportFigures/HoffmanSelection_Galsim_Distribution_Total.pdf"
fig.savefig(save_path, bbox_inches='tight', pad_inches=0)
