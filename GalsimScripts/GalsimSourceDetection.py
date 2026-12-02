from astropy.io import fits
import matplotlib.pyplot as plt
from photutils.segmentation import detect_sources, SourceCatalog, detect_threshold
from photutils.background import Background2D, MedianBackground
from photutils.utils import calc_total_error
import numpy as np
import pandas as pd
import os
from astropy.stats import SigmaClip

hdu_fs = fits.open(f'../FlagshipCatalogues/SmallFlagshipFiltered_5000.fits')
data_fs = hdu_fs[1].data


bands = ['g', 'r', 'z']

for band in bands:

    # Read in Galsim Image
    hdu = fits.open(f'GalsimImages/SmallFlagship_Galsim_{band}_band_5000.fits')

    # Loop over detection parameters
    sigmas = [1.5] #,2,3]
    pixels = [4] #,5,6]

    for npix in pixels:
        for sigma in sigmas:

            flux_list = []
            flux_err_list = []
            mag_list = []
            mag_err_list = []
            SNR_list = []
            eps1_list = []
            eps2_list = []
            Shape_g1_list = []
            Shape_g2_list = []
            Shape_kappa_list = []
            cat_flux_list = []

            # Loop over sources
            for i in range(len(hdu)):

                # Extract galaxy
                data = hdu[i].data

                # Open bkg estimates
                df = pd.read_csv('BackgroundEstimates.dat', delimiter='\t')
                bkg_rms = df[f'{band}-band_flagship'][0]

                # Create segmentation map
                segment_map = detect_sources(data, threshold=sigma*bkg_rms, npixels=npix)

                # Skip over non detections
                if segment_map is None:
                    continue

                # Image dimensions
                xdim, ydim = data.shape

                # Create catalogue
                cat = SourceCatalog(data=data, segment_img=segment_map, error=bkg_rms*np.ones((xdim, ydim)),
                                    background=bkg_rms*np.ones((xdim, ydim), dtype=np.float64))
                tbl = cat.to_table()

                # Only have sections at centre of image
                xc = tbl['xcentroid'].value
                yc = tbl['ycentroid'].value

                source_mask = np.isclose(tbl['xcentroid'].value, xdim/2, atol=2) & np.isclose(tbl['ycentroid'].value, ydim/2, atol=1)
                cat = cat[source_mask]
                tbl = tbl[source_mask]

                # Account for empty table
                if len(tbl) == 0:
                    continue

                # plt.imshow(data, origin='lower')
                # plt.scatter(tbl['xcentroid'], tbl['ycentroid'], color='red')
                # cat.plot_kron_apertures()
                # plt.title(f'{band} + {sigma} + {npix}')
                # plt.show()

                # Extract flux and flux error
                # Devide by previous factor to get actual value
                flux = tbl['kron_flux'].value[0]
                flux_err = tbl['kron_fluxerr'].value[0]
                mag = -2.5 * np.log10(flux) - 48.6
                mag_err = (2.5 / np.log(10)) * (flux_err / flux)
                SNR = flux / flux_err

                # Extract shape information
                eps1 = data_fs['eps_1_gal'][i]
                eps2 = data_fs['eps_2_gal'][i]
                gamma1 = data_fs['gamma1'][i]
                gamma2 = data_fs['gamma2'][i]
                kappa = data_fs['kappa'][i]

                # Extract catalogue flux
                cat_flux = data_fs[f'blanco_decam_{band}_el_model3_ext'][i]

                # Append
                cat_flux_list.append(cat_flux)
                flux_list.append(flux)
                flux_err_list.append(flux_err)
                mag_list.append(mag)
                mag_err_list.append(mag_err)
                SNR_list.append(SNR)
                eps1_list.append(eps1)
                eps2_list.append(eps2)
                Shape_g1_list.append(gamma1)
                Shape_g2_list.append(gamma1)
                Shape_kappa_list.append(kappa)

            df = pd.DataFrame({
                'cat_flux': cat_flux_list,
                'flux': flux_list,
                'flux_err': flux_err_list,
                'mag': mag_list,
                'mag_err': mag_err_list,
                'SNR': SNR_list,
                'eps1': eps1_list,
                'eps2': eps2_list,
                'gamma1': Shape_g1_list,
                'gamma2': Shape_g2_list,
                'kappa': Shape_kappa_list
            })

            df.to_csv(f'FSGalsimDetection/SmallFlagship_Galsim_{band}_band_5000_{sigma}xbkg_{npix}pix', sep='\t', index=False)

