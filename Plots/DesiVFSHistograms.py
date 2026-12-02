import numpy as np
import matplotlib.pyplot as plt
from astropy.table import Table
import pandas as pd

# Want redshift, u-m, and magnitude distributions

# Catalogue Paths
path_fs = "../FlagshipCatalogues"
path_gs = "../Galsim/GalsimDetections"

lums = ["Low", "Mid", "High"]

params = ["Redshift", "Colour", "Magnitude"]
idx = int(input("Choose index Redshift [0], Colour [1], or Magnitude [2] : "))
param = params[idx]

print("Selected:", param)

fig, ax = plt.subplots(1, 3, figsize=(15, 6))
for i, lum in enumerate(lums):
    file_fs = f"/GalsimRed_{lum}Lums.fits"
    file_gs = f"/GalsimOriginalReds_{lum}Lums.dat"

    total_path_fs = path_fs + file_fs
    total_path_gs = path_gs + file_gs

    table_fs = Table.read(total_path_fs)
    cat_fs = table_fs.to_pandas()

    cat_gs = pd.read_csv(total_path_gs, delimiter="\t")

    if param == "Redshift":
        redshift_fs = cat_fs["true_redshift_gal"]
        redshift_gs = cat_gs["true_redshift_gal"]

        ax[i].hist(redshift_gs, bins=50, label="Galsim", histtype="step")
        ax[i].hist(redshift_fs, bins=50, label="Flagship", histtype="step")
        ax[i].set_xlabel("Redshift")

    elif param == "Colour":
        subaru_flux_fs = cat_fs["subaru_r_abs"]
        subaru_flux_gs = cat_gs["subaru_r_abs"]

        cfht_flux_fs = cat_fs["cfht_u_abs"]
        cfht_flux_gs = cat_gs["cfht_u_abs"]

        def mag_abs(flux_abs):
            h=0.67
            return -2.5 * np.log10(flux_abs) - 48.6 + 5 * np.log10(h)

        subaru_mag_fs = mag_abs(subaru_flux_fs)
        subaru_mag_gs = mag_abs(subaru_flux_gs)

        cfht_mag_fs = mag_abs(cfht_flux_fs)
        cfht_mag_gs = mag_abs(cfht_flux_gs)

        colour_fs = cfht_mag_fs - subaru_mag_fs
        colour_gs = cfht_mag_gs - subaru_mag_gs

        ax[i].hist(colour_gs, bins=50, label="Galsim", histtype="step")
        ax[i].hist(colour_fs, bins=50, label="Flagship", histtype="step")
        ax[i].set_xlabel(r"M$_\mathrm{u}$ - M$_\mathrm{r}$")

    elif param == "Magnitude":
        blanco_decam_g_fs = cat_fs["blanco_decam_g_el_model3_ext"]
        blanco_decam_g_gs = cat_gs["blanco_decam_g_el_model3_ext"]


        def mag(flux):
            return -2.5 * np.log10(flux) - 48.6

        blanco_decam_mag_fs = mag(blanco_decam_g_fs)
        blanco_decam_mag_gs = mag(blanco_decam_g_gs)

        ax[i].hist(blanco_decam_mag_gs, bins=50, label="Galsim", histtype="step")
        ax[i].hist(blanco_decam_mag_fs, bins=50, label="Flagship", histtype="step")
        ax[i].set_xlabel(r'mag$_\mathrm{g}$')


    ax[i].set_title(f"{lum} Luminosity")
    ax[i].grid()
    ax[i].legend()
    ax[i].set_box_aspect(1)

plt.tight_layout()
plt.show()