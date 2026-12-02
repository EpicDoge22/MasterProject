import numpy as np
from astropy.io import fits
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import os
import pandas as pd

plt.rcParams.update({
    "font.size": 20,  # Default font size
    "axes.titlesize": 24,  # Title
    "axes.labelsize": 22,  # X and Y labels
    "xtick.labelsize": 18,  # X tick labels
    "ytick.labelsize": 18,  # Y tick labels
    "legend.fontsize": 18,
    "figure.titlesize": 26
})

# Open DESI cat.
hdu = fits.open('../DESIFiles/DesiCatalogues/sweep-000m005-010p000.fits')
# hdu_ex = fits.open('DesiCatalogues/sweep-000m005-010p000-ex.fits')
data = hdu[1].data
# data_ex = hdu_ex[1].data

# Apply mask
maskbits = data['MASKBITS']
fitbits = data['FITBITS']
anymask_z = data['ANYMASK_Z']
anymask_g = data['ANYMASK_G']
anymask_r = data['ANYMASK_R']
data_mask = (maskbits == 0) & (fitbits == 0) & (anymask_z == 0) & (anymask_g == 0) & (anymask_r == 0)

data = data[data_mask]
# data_ex = data_ex[data_mask]

# Mask morphologies
morph_mask = (data['SHAPE_R'] > 0) & (data['SERSIC'] > 0)
data = data[morph_mask]
# data_ex = data_ex[morph_mask]

# Loop over parameters
bands = ['g', 'r', 'z']
sigmas = [1.5]  #, 2, 3]
pixels = [4]  #, 5, 6]

# for sigma in sigmas:
#     for npix in pixels:

# Set up figure
fig, ax = plt.subplots(1, 3, figsize=(18, 6.5))

for i, band in enumerate(bands):

    # Open Galsim file
    dfname = f'Galsim_DESI_Detections_{band}_band_1.5xbkg_4pix'
    df = pd.read_csv(f'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc'
                     f'\\Master Project\\MasterProject\\DESIFiles\\DESIGalsimDetection\\{dfname}', delimiter='\t')

    dfname_bright = f'Galsim_DESI_Detections_Bright_Sources_{band}_band_1.5xbkg_4pix'
    df_bright = pd.read_csv(f'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc'
                            f'\\Master Project\\MasterProject\\DESIFiles\\DESIGalsimDetection\\{dfname_bright}', delimiter='\t')

    dfname_fs = f'SmallFlagship_Galsim_{band}_band_5000_1.5xbkg_4pix'
    df_fs = pd.read_csv(f'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc'
                        f'\\Master Project\\MasterProject\\GalsimScripts\\FSGalsimDetection\\{dfname_fs}', delimiter='\t')

    # Magnitude offset
    delta_mag = 0.5

    # Extract magnitude and SNR
    mag_galsim = df['mag'] + delta_mag
    SNR_galsim = df['SNR']

    mag_galsim_bright = df_bright['mag'] + delta_mag
    SNR_galsim_bright = df_bright['SNR']

    mag_galsim = pd.concat([mag_galsim, mag_galsim_bright])
    SNR_galsim = pd.concat([SNR_galsim, SNR_galsim_bright])

    mag_fs = df_fs['mag'] + delta_mag
    SNR_fs = df_fs['SNR']

    # Extract flux
    flux = data[f'FLUX_{band.capitalize()}']

    # Compute magnitude
    mag = 22.5 - 2.5 * np.log10(flux)

    # Extract inverse variance and nea
    var_inv = data[f'FLUX_IVAR_{band.capitalize()}']
    # nea = data_ex[f'nea_{band}']
    sig = np.sqrt(1 / var_inv)  # * nea))

    # Calculate SNR
    SNR = flux / sig

    # Apply mask for finite values
    mask = np.isfinite(mag) & np.isfinite(SNR)
    mag = mag[mask]
    SNR = SNR[mask]

    # Make plot
    sc = ax[i].scatter(mag, SNR, rasterized=True, s=1, marker='.',
                       label='DESI Catalogue', color='royalblue')
    ax[i].scatter(mag_galsim, SNR_galsim,  label='DESI Galsim', s=5, color='lightcoral')
    # ax[i].scatter(mag_galsim_bright, SNR_galsim_bright, s=5)
    ax[i].scatter(mag_fs, SNR_fs, label='Flagship Galsim', s=5, color='lightgreen')
    ax[i].set_xlabel(f'{band} band')
    ax[i].set_box_aspect(1)
    # ax[i].set_xlabel(f'mag$_{{{band}}}$')
    ax[i].grid()
    ax[i].set_ylim(ymin=0, ymax=200)
    # ax[i].set_yscale('log')

    # Use x-lim to make zoom ins
    ax[i].set_xlim(xmin=21, xmax=26)

    # Find mean and spread in magnitude bins
    bins = np.arange(15, 30, 1)

    for bin in bins:
        # Mask out SNR values
        bin_mask = (mag >= bin) & (mag <= bin + 1)
        SNR_masked = SNR[bin_mask]

        bin_mask_galsim = (mag_galsim >= bin) & (mag_galsim <= bin + 1)
        SNR_masked_galsim = SNR_galsim[bin_mask_galsim]

        bin_mask_fs = (mag_fs >= bin) & (mag_fs <= bin + 1)
        SNR_fs_masked = SNR_fs[bin_mask_fs]

        # Find mean and spread
        mean_SNR = np.mean(SNR_masked)
        std_SNR = np.std(SNR_masked)

        mean_SNR_galsim = np.mean(SNR_masked_galsim)
        std_SNR_galsim = np.std(SNR_masked_galsim)

        mean_SNR_fs = np.mean(SNR_fs_masked)
        std_SNR_fs = np.std(SNR_fs_masked)

        # Set magnitude midpoint
        mag_mid = bin + 0.5

        # Add to plot
        ax[i].errorbar(mag_mid - 0.1, mean_SNR, yerr=std_SNR, color='darkblue', ecolor='darkblue', capsize=5)
        ax[i].scatter(mag_mid - 0.1, mean_SNR, color='darkblue', s=10)

        ax[i].errorbar(mag_mid, mean_SNR_galsim, yerr=std_SNR_galsim, color='darkred', ecolor='darkred', capsize=5)
        ax[i].scatter(mag_mid, mean_SNR_galsim, color='darkred', s=10)

        ax[i].errorbar(mag_mid + 0.1, mean_SNR_fs, yerr=std_SNR_fs, color='darkgreen', ecolor='darkgreen', capsize=5)
        ax[i].scatter(mag_mid + 0.1, mean_SNR_fs, color='darkgreen', s=10)

    if i == 0:
        legend_handles = [
            Line2D([0], [0], marker='o', color='w',
                   markerfacecolor='royalblue', markersize=10,
                   linestyle='None', label='DESI Catalogue'),

            Line2D([0], [0], marker='o', color='w',
                   markerfacecolor='lightcoral', markersize=10,
                   linestyle='None', label='DESI Galsim'),

            Line2D([0], [0], marker='o', color='w',
                   markerfacecolor='lightgreen', markersize=10,
                   linestyle='None', label='Flagship Catalogue')
        ]

        ax[i].set_ylabel('SNR')
        ax[i].legend(handles=legend_handles)

    if i != 0:
        ax[i].set_yticklabels([])

plt.tight_layout()
# plt.suptitle(f'Threshold={sigma}xbkg     # Pixels={npix}')
plt.show()
#
filename = f'SNR_Galsim.pdf'
output_dir = 'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\Master Project\\ReportFigures'
fig.savefig(os.path.join(output_dir, filename), bbox_inches='tight', pad_inches=0)
