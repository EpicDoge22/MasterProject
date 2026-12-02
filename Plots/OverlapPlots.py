import matplotlib.pyplot as plt
import pandas as pd
from scipy.interpolate import interpn
import numpy as np
from mpl_toolkits.axes_grid1 import make_axes_locatable


def scatter_color_plot(cat, x_arg, y_arg):
    bins = 50
    cat.reset_index(inplace=True)
    x_in = cat[x_arg]
    y_in = cat[y_arg]
    data, x_e, y_e = np.histogram2d(x_in, y_in, bins=bins, density=True)
    z = interpn((0.5 * (x_e[1:] + x_e[:-1]), 0.5 * (y_e[1:] + y_e[:-1])), data, np.vstack([x_in, y_in]).T,
                method="splinef2d", bounds_error=False)

    # Sorting objects so the densest are plotted last
    idx = z.argsort()
    x, y, z = x_in[idx], y_in[idx], z[idx]

    return x, y, z


def colorbar(mappable):
    ax = mappable.axes
    fig = ax.figure
    divider = make_axes_locatable(ax)
    cax = divider.append_axes("right", size="5%", pad=0.05)
    return fig.colorbar(mappable, cax=cax).ax.tick_params(labelsize=14)




# for i, lum in enumerate(["High", "Mid", "Low"]):
file = f"../Catalogues/GalsimCatalogues/HoffmanSelectionRedOnly_GalsimCatalogue_sigma=5_Low_Low.dat"
file2 = f"../Catalogues/GalsimCatalogues/HoffmanSelectionRedOnly_GalsimCatalogue_sigma=5_Low_High.dat"

df = pd.read_csv(file, delimiter='\t')
df2 = pd.read_csv(file2, delimiter='\t')

fig, ax = plt.subplots(1, 2, figsize=(5, 4))
ax[0].hist2d(df['eps1_gal'], df['eps2_gal'], bins=100)
ax[0].set_xlim(xmin=-0.1, xmax=0.1)
ax[0].set_ylim(ymin=-0.1, ymax=0.1)
ax[0].set_box_aspect(1)
ax[1].hist2d(df2['eps1_gal'], df2['eps2_gal'], bins=100)
ax[1].set_xlim(xmin=-0.1, xmax=0.1)
ax[1].set_ylim(ymin=-0.1, ymax=0.1)
ax[1].set_box_aspect(1)
ax[1].set_yticklabels([])
plt.tight_layout()
plt.show()

# fig, ax = plt.subplots(1, 1, figsize=(5, 4))
#
# eps = np.sqrt(df['eps1_gal'] ** 2 + df['eps2_gal'] ** 2)
# eps2 = np.sqrt(df2['eps1_gal'] ** 2 + df2['eps2_gal'] ** 2)
#
# q = (1 - eps) / (1 + eps)
# q2 = (1 - eps2) / (1 + eps2)
# bin = np.linspace(0,1,50)
# ax.hist(q, bins=bin, histtype='step', label="Low Low")
# ax.hist(q2, bins=bin, histtype='step', label="Low High")
# ax.legend()
# ax.set_xlabel("q=b/a")
# ax.set_box_aspect(1)
# plt.tight_layout()
# plt.show()

# fig, ax = plt.subplots(1,1, figsize=(10,8))
# sc = ax.scatter(df['ra_gal'], df['dec_gal'], c=df['true_redshift_gal'], s=0.001, rasterized=True)
# fig.colorbar(sc, ax=ax)
# ax.set_xlabel("Ra")
# ax.set_ylabel("Dec")
# plt.show()


# fig, ax = plt.subplots(1, 3, figsize=(10, 4))
# eps = np.sqrt(df['eps1_gal'] ** 2 + df['eps2_gal'] ** 2)
# eps2 = np.sqrt(df2['eps1_gal'] ** 2 + df2['eps2_gal'] ** 2)
#
# q = (1 - eps) / (1 + eps)
# q2 = (1 - eps2) / (1 + eps2)

# 1. Compute histograms with np.histogram2d (same bins for both)
# h1, xedges, yedges = np.histogram2d(q, df['true_redshift_gal'], bins=100)
# h2, _, _ = np.histogram2d(q2, df2['true_redshift_gal'], bins=[xedges, yedges])
#
# # 2. Plot the two histograms (re-using the same bins so they match)
# ax[0].hist2d(q, df['true_redshift_gal'], label="Normal", bins=[xedges, yedges])
# ax[0].set_xlabel(r"b/a")
# ax[0].set_box_aspect(1)
# ax[0].set_ylabel(r"Redshift")
#
# ax[1].hist2d(q2, df2['true_redshift_gal'], label="Boosted", bins=[xedges, yedges])
# ax[1].set_box_aspect(1)
# ax[1].set_xlabel(r"b/a")
#
# # 3. Residual plot
# residual = h1 - h2
#
# # pcolormesh needs the transpose of H because of how np.histogram2d orders axes
# im = ax[2].pcolormesh(xedges, yedges, residual.T, cmap='RdBu_r', shading='auto')
#
# # Center colorbar on zero
# vmax = np.abs(residual).max()
# im.set_clim(-vmax, vmax)
#
# ax[2].set_box_aspect(1)
# ax[2].set_xlabel(r"b/a")
# ax[2].set_title("Normal - Boosted")
# fig.colorbar(im, ax=ax[2])

# plt.tight_layout()
# plt.show()

# #
# bins = np.linspace(-1, 1, 100)
# fig, ax = plt.subplots(1, 2, figsize=(6, 4))
#
# ax[0].hist(df['eps1_gal'], histtype='step', label='Low Low', bins=bins)
# ax[0].hist(df2['eps1_gal'], histtype='step', label='Low High', bins=bins)
# ax[0].legend(loc='upper left')
# ax[0].set_xlabel(r"$\epsilon_1$")
# ax[0].set_box_aspect(1)
#
# ax[1].hist(df['eps2_gal'], histtype='step', label='Low Low', bins=bins)
# ax[1].hist(df2['eps2_gal'], histtype='step', label='Low High', bins=bins)
# ax[1].set_xlabel(r"$\epsilon_2$")
# ax[1].set_box_aspect(1)
#
# plt.tight_layout()
# plt.show()

# print(len(df))
# print(len(df2))
# df_merged = df.merge(df2,
#                      on=['halo_id', 'galaxy_id'],
#                      how='inner',
#                      suffixes=('_normal', '_boosted'))

# fig, ax = plt.subplots(1, 2, figsize=(8, 4))
# ax[0].scatter(df_merged['eps1_gal_normal'], df_merged['eps1_gal_boosted']/df_merged['eps1_gal_normal'], s=0.01)
# ax[0].set_ylim(ymin=-10, ymax=10)
# ax[1].scatter(df_merged['eps2_gal_normal'], df_merged['eps2_gal_boosted']/df_merged['eps2_gal_normal'], s=0.01)
# ax[1].set_ylim(ymin=-10, ymax=10)
# plt.show()

# fig, ax = plt.subplots(1, 2, figsize=(8, 4))
#
# for i, file in enumerate(files):
#     df = pd.read_csv(file, delimiter='\t')
#     x, y, z = scatter_color_plot(cat=df, x_arg='eps1_gal', y_arg='eps2_gal')
#
#     sc1 = ax[i].scatter(x, y, c=z, cmap='viridis', s=0.01, vmin=0, vmax=10)
#     colorbar(sc1)
#     # ax[i].plot([-1, 1], [-1, 1], linestyle='--', color='black')
#     # ax[i].grid()
#     ax[i].set_xlabel(r"$\epsilon_1$")
#     ax[i].set_box_aspect(1)
#     ax[i].set_xlim(xmin=-1, xmax=1)
#     ax[i].set_ylim(ymin=-1, ymax=1)
#
# ax[0].set_ylabel(r"$\epsilon_2$")
# plt.tight_layout()
# plt.show()
