import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.table import Table


def mag(flux):
    return -2.5 * np.log10(flux) - 48.6


def LRG_mask(data, fibre=True):
    """
    Return LRG in data based on DESI selection
    :param zfibre: indicate if z-fibre is seperately taken into account (True) or not (False)
    :param data: Input data
    :return: masked LRG data
    """

    flux_w1 = data['flux_w1_flagship']

    mag_g = data['mag_g_galsim']
    mag_r = data['mag_r_galsim']
    mag_z = data['mag_z_galsim']
    mag_w1 = mag(flux_w1)

    colour_zmw1 = mag_z - mag_w1
    colour_rmz = mag_r - mag_z
    colour_gmw1 = mag_g - mag_w1
    colour_rmw1 = mag_r - mag_w1

    mask_colour_rw1 = (colour_zmw1 > (0.8 * colour_rmz - 0.6))
    mask_grw1 = (colour_gmw1 > 2.9) | (colour_rmw1 > 1.8)
    mask_rw1 = (((colour_rmw1 > (1.8 * (mag_w1 - 17.14))) & (colour_rmw1 > (mag_w1 - 16.33)))
                | (colour_rmw1 > 3.3))

    if not fibre:
        mask = mask_colour_rw1 & mask_grw1 & mask_rw1
        data_masked = data[mask]
        return data_masked

    mag_z_fibre = data['mag_z_fibre']
    mask_z_fibre = (mag_z_fibre < 21.10)

    mask = mask_z_fibre & mask_colour_rw1 & mask_grw1 & mask_rw1
    data_masked = data[mask]
    return data_masked


path = "../Galsim/GalsimDetections/HoffmanSelectionRedOnly_10000_zfibre.dat"
df = pd.read_csv(path, delimiter='\t')

df_LRG = LRG_mask(df, fibre=True)
save_path = "../Catalogues/LRGCatalogues/HoffmanSelectionRedOnly_10000_zfibre_LRG.dat"
df_LRG.to_csv(save_path, sep='\t', index=False)
