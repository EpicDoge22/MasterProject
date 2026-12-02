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

file = "../Catalogues/LRGCatalogues/HoffmanSelectionRedOnly_10000_zfibre_LRG.dat"
file2 = "../Catalogues/LRGCatalogues/HoffmanSelectionRedOnly_10000_zfibre_fibre_images_LRG.dat"

df = pd.read_csv(file, delimiter='\t')
df2 = pd.read_csv(file2, delimiter='\t')

# df_total = df.merge(df2, how='inner',
#                     on=['halo_id', 'galaxy_id'],
#                     suffixes=('_normal', '_gaussian'))
#
# print(len(df_total))
# fig, ax = plt.subplots(1, 3, figsize=(10, 4))
#
# ax[0].scatter(df_total['mag_g_galsim_normal'], df_total['mag_g_galsim_gaussian'], s=1)
# ax[0].plot([15, 28], [15, 28], linestyle='--', color='k', linewidth=1)
# ax[0].set_xlabel("g-band DESI PSF")
# ax[0].set_ylabel("g-band Fibre PSF")
# ax[0].grid()
# ax[0].set_box_aspect(1)
# ax[0].set_xlim(xmin=15, xmax=28)
# ax[0].set_ylim(ymin=15, ymax=28)
#
# ax[1].scatter(df_total['mag_r_galsim_normal'], df_total['mag_r_galsim_gaussian'], s=1)
# ax[1].plot([15, 26], [15, 26], linestyle='--', color='k', linewidth=1)
# ax[1].set_xlabel("r-band DESI PSF")
# ax[1].set_ylabel("r-band Fibre PSF")
# ax[1].grid()
# ax[1].set_box_aspect(1)
# ax[1].set_xlim(xmin=15, xmax=26)
# ax[1].set_ylim(ymin=15, ymax=26)
#
# ax[2].scatter(df_total['mag_z_galsim_normal'], df_total['mag_z_galsim_gaussian'], s=1)
# ax[2].plot([15, 26], [15, 26], linestyle='--', color='k', linewidth=1)
# ax[2].set_xlabel("z-band DESI PSF")
# ax[2].set_ylabel("z-band Fibre PSF")
# ax[2].grid()
# ax[2].set_box_aspect(1)
# ax[2].set_xlim(xmin=15, xmax=26)
# ax[2].set_ylim(ymin=15, ymax=26)
#
# plt.tight_layout()
# plt.show()
# fig.savefig("../../ReportFigures/magDSFvsmagFibre.pdf", bbox_inches='tight', pad_inches=0)

fig2, ax = plt.subplots(1, 3, figsize=(10, 4))

ax[0].hist(df['mag_g_galsim'], histtype='step', bins=np.arange(18,25,0.5), label='DESI')
ax[0].hist(df2['mag_g_galsim'],linestyle='--', histtype='step', bins=np.arange(18,25,0.5), label='Fibre')
ax[0].set_xlabel('g-band')
ax[0].set_ylabel('Counts')
ax[0].legend(loc='upper left')#, bbox_to_anchor=(1.7, 1.3), ncol=2)
ax[0].grid()
ax[0].set_box_aspect(1)
ax[0].set_ylim(ymin=0, ymax=400)

ax[1].hist(df['mag_r_galsim'], histtype='step', bins=np.arange(18,23,0.5))
ax[1].hist(df2['mag_r_galsim'], histtype='step', bins=np.arange(18,23,0.5),linestyle='--',)
ax[1].set_xlabel('r-band')
ax[1].grid()
ax[1].set_box_aspect(1)
ax[1].set_ylim(ymin=0, ymax=400)
ax[1].set_yticklabels([])

ax[2].hist(df['mag_z_galsim'], histtype='step', bins=np.arange(16,23,0.5))
ax[2].hist(df2['mag_z_galsim'], histtype='step', bins=np.arange(16,23,0.5),linestyle='--',)
ax[2].set_xlabel('z-band')
ax[2].grid()
ax[2].set_box_aspect(1)
ax[2].set_ylim(ymin=0, ymax=400)
ax[2].set_yticklabels([])

# plt.tight_layout()
plt.show()
fig2.savefig("../../ReportFigures/NormalvsFibrePSFHistogram.pdf", bbox_inches='tight', pad_inches=0)