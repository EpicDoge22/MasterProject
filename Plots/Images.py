import matplotlib.pyplot as plt
from astropy.io import fits
from matplotlib.colors import LogNorm
import numpy as np
from scipy.interpolate import interpn


def scatter_color_plot(x_in, y_in):
    bins = 500
    # x_in.reset_index(inplace=True)
    # y_in.reset_index(inplace=True)
    data, x_e, y_e = np.histogram2d(x_in, y_in, bins=bins, density=True)
    z = interpn((0.5 * (x_e[1:] + x_e[:-1]), 0.5 * (y_e[1:] + y_e[:-1])), data, np.vstack([x_in, y_in]).T,
                method="splinef2d", bounds_error=False)

    # Sorting objects so the densest are plotted last
    idx = z.argsort()
    x, y, z = x_in[idx], y_in[idx], z[idx]

    return x, y, z


# def colorbar(mappable):
#     ax = mappable.axes
#     fig = ax.figure
#     divider = make_axes_locatable(ax)
#     cax = divider.append_axes("right", size="5%", pad=0.05)
#     return fig.colorbar(mappable, cax=cax).ax.tick_params(labelsize=14)


path = "../FlagshipCatalogues/PeculiarVelocitites.fits"
hdu = fits.open(path)

data = hdu[1].data

z_real = data['true_redshift_gal']
z_obs = data['observed_redshift_gal']
ratio = z_real/z_obs
r = data['r_gal']

x,y,z = scatter_color_plot(x_in=r, y_in=ratio)

fig, ax = plt.subplots(1, 1, figsize=(10, 5))
ax.scatter(x, y, c=z, s=0.01, rasterized=True, zorder=9)
# plt.scatter(r, z_obs, s=0.01, rasterized=True)
ax.plot([0, 4400], [1, 1], color='black', linestyle='--', linewidth=1, zorder=10)
ax.set_ylabel(r'z$_\mathrm{real}$ / z$_\mathrm{obs}$')
ax.set_xlabel(r'r$_\mathrm{gal}$ [Mpc h$^{-1}$]')
ax.set_xlim(xmin=0, xmax=4400)
ax.set_ylim(ymin=0.8, ymax=1.2)
ax.grid()
plt.show()
