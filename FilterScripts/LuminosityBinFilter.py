import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.table import Table


def mag_abs(flux_abs):
    h = 0.67
    return -2.5 * np.log10(flux_abs) - 48.6 + 5 * np.log10(h)


# Colour
def umr(flux_u, flux_r):
    Mu = mag_abs(flux_u)
    Mr = mag_abs(flux_r)
    return Mu - Mr


# Write new fits file
def new_fits(data, header, hdu, path):
    hdu_new = fits.BinTableHDU(data=data, header=header)
    hdul_new = fits.HDUList([hdu[0], hdu_new])
    hdul_new.writeto(path, overwrite=True)


# Magnitude Cut
lums = ['Low','High'] # 'Mid',

path = "../Catalogues/GalsimCatalogues/HoffmanSelectionRedOnly_GalsimCatalogue_sigma=5_Low.dat"
cat = pd.read_csv(path, delimiter='\t')
# cat['M_r'] = -2.5 * np.log10(cat['flux_r_abs_flagship']) - 48.6 + 5 * np.log10(0.67)
split = pd.qcut(cat['M_r'], 2, retbins=True)
#
# M_r_boundaries = [[split[1][3], split[1][2]],
#                   [split[1][2], split[1][1]],
#                   [split[1][1], split[1][0]]]

mask_low = cat['M_r'] > split[1][1]
mask_mid = cat['M_r'] <= split[1][1]
# mask_high = cat['M_r'] <= M_r_boundaries[2][0]
masks = [mask_low, mask_mid] #, mask_high]

for i, mask in enumerate(masks):
    cat_mask = cat[mask]
    print(len(cat_mask))
    save_path = f"../Catalogues/LRGCatalogues/HoffmanSelectionRedOnly_GalsimCatalogue_LRG_no_fibre_Low_{lums[i]}.dat"
    cat_mask.to_csv(save_path, sep='\t', index=False)
