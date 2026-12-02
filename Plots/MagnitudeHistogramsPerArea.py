import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from astropy.io import fits
from astropy.table import Table
import os

plt.rcParams.update({
    "font.size": 20,  # Default font size
    "axes.titlesize": 24,  # Title
    "axes.labelsize": 22,  # X and Y labels
    "xtick.labelsize": 18,  # X tick labels
    "ytick.labelsize": 18,  # Y tick labels
    "legend.fontsize": 18,
    "figure.titlesize": 26
})

# Open DESI
hdul_desi = fits.open('../DESIFiles/DesiCatalogues/sweep-000m005-010p000.fits')
data_desi = hdul_desi[1].data

# Extract bit masks
maskbits = data_desi['MASKBITS']
fitbits = data_desi['FITBITS']
anymask_z = data_desi['ANYMASK_Z']
anymask_g = data_desi['ANYMASK_G']
anymask_r = data_desi['ANYMASK_R']
#
# # Mask the data according to the bits
data_mask = (maskbits == 0) & (fitbits == 0) & (anymask_z == 0) & (anymask_g == 0) & (anymask_r == 0)
data_desi = data_desi[data_mask]

# Open galsim detections
flagship_galsim_g = pd.read_csv("../Galsim/FSGalsimDetection/SmallFlagship_Galsim_g_band_5000_1.5xbkg_4pix",
                                delimiter='\t')
flagship_galsim_r = pd.read_csv("../Galsim/FSGalsimDetection/SmallFlagship_Galsim_r_band_5000_1.5xbkg_4pix",
                                delimiter='\t')
flagship_galsim_z = pd.read_csv("../Galsim/FSGalsimDetection/SmallFlagship_Galsim_z_band_5000_1.5xbkg_4pix",
                                delimiter='\t')
flagship_galsim = [flagship_galsim_g, flagship_galsim_r, flagship_galsim_z]

desi_galsim_g = pd.read_csv("../DESIFiles/DESIGalsimDetection/Galsim_DESI_Detections_g_band_1.5xbkg_4pix",
                            delimiter='\t')
desi_galsim_r = pd.read_csv("../DESIFiles/DESIGalsimDetection/Galsim_DESI_Detections_r_band_1.5xbkg_4pix",
                            delimiter='\t')
desi_galsim_z = pd.read_csv("../DESIFiles/DESIGalsimDetection/Galsim_DESI_Detections_z_band_1.5xbkg_4pix",
                            delimiter='\t')
desi_galsim = [desi_galsim_g, desi_galsim_r, desi_galsim_z]


def normalised_histogram(data, area, factor, bins):
    counts, edges = np.histogram(data, bins=bins)
    counts_norm = counts / area * factor
    bin_centres = 0.5 * (edges[1:] + edges[:-1])
    return bin_centres, counts_norm


# Calculate DESI area for sinusoidal projection
ra_min, ra_max = 180, 190
dec_min, dec_max = -5, 0
dec_mid = (dec_min + dec_max) / 2
dec_mid = np.radians(dec_mid)
area_desi = (ra_max - ra_min) * (dec_max - dec_min) * np.cos(dec_mid)  # deg^2

# Calculate Flagship area via Solid Angle
r_euclid = np.deg2rad(2)
area_euclid = 2 * np.pi * (1 - np.cos(r_euclid))  # sr=rad^2
area_euclid = np.rad2deg(np.rad2deg(area_euclid))  # deg^2, apply degrees twice to go from rad^2 to deg^2

fig, ax = plt.subplots(1, 3, figsize=(18, 6.5))

# Loop over parameters
bands = ['g', 'r', 'z']

# Set bins
bins = np.arange(18, 30, 0.5)

for i, band in enumerate(bands):
    desi_sim = desi_galsim[i]
    flagship_sim = flagship_galsim[i]

    # Extract magnitude
    flux_desi = data_desi[f'FLUX_{band.capitalize()}']
    mag_desi = 22.5 - 2.5 * np.log10(flux_desi)
    mag_desi_galsim = desi_sim['mag'] + 0.5
    mag_flagship_galsim = flagship_sim[f'mag'] + 0.5

    bin_centres_desi, counts_norm_desi = (
        normalised_histogram(data=mag_desi, area=area_desi, factor=1, bins=bins))
    bin_centres_desi_galsim, counts_norm_desi_galsim = (
        normalised_histogram(data=mag_desi_galsim, area=area_desi, factor=(5376115 / 2000), bins=bins))
    bin_centres_flagship_galsim, counts_norm_flagship_galsim = (
        normalised_histogram(data=mag_flagship_galsim, area=area_euclid, factor=(5614913 / 5000), bins=bins))

    ax[i].step(bin_centres_desi, counts_norm_desi, where='mid', label='DESI Catalogue')
    ax[i].step(bin_centres_desi_galsim, counts_norm_desi_galsim, where='mid', label='DESI Galsim')
    ax[i].step(bin_centres_flagship_galsim, counts_norm_flagship_galsim, where='mid', label='Flagship Galsim')
    ax[i].set_box_aspect(1)
    ax[i].grid()
    ax[i].set_ylim(ymin=0, ymax=25000)
    ax[i].set_xlim(xmin=18, xmax=29)
    ax[i].set_xlabel(f"{band}-band")

ax[0].set_ylabel(r'N$_\mathrm{galaxies}$ mag$^{-1}$ deg$^{-2}$')
ax[0].legend(loc='upper left')
ax[1].set_yticklabels([])
ax[2].set_yticklabels([])

plt.tight_layout()
plt.show()

save_path = "../../ReportFigures/HistogramsPerArea.pdf"
fig.savefig(save_path, bbox_inches='tight', pad_inches=0 )
