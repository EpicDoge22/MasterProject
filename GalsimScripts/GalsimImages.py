from astropy.io import fits
import matplotlib.pyplot as plt

fig, ax = plt.subplots(4, 3, figsize=(7, 10), constrained_layout=True)
for j, index in enumerate([138, 40, 106, 169]):

    pathg = f"GalsimImages/SmallFlagship_Galsim_g_band_5000.fits"
    pathr = f"GalsimImages/SmallFlagship_Galsim_r_band_5000.fits"
    pathz = f"GalsimImages/SmallFlagship_Galsim_z_band_5000.fits"

    hdug = fits.open(pathg)
    hdur = fits.open(pathr)
    hduz = fits.open(pathz)

    imgg = hdug[index].data
    imgr = hdur[index].data
    imgz = hduz[index].data

    ax[j, 0].imshow(imgg, origin='lower')
    ax[j, 1].imshow(imgr, origin='lower')
    ax[j, 2].imshow(imgz, origin='lower')

    ax[j, 0].set_yticklabels([])
    ax[j, 0].set_xticklabels([])
    ax[j, 0].set_yticks([])
    ax[j, 0].set_xticks([])

    ax[j, 1].set_yticklabels([])
    ax[j, 1].set_xticklabels([])
    ax[j, 1].set_yticks([])
    ax[j, 1].set_xticks([])

    ax[j, 2].set_yticklabels([])
    ax[j, 2].set_xticklabels([])
    ax[j, 2].set_yticks([])
    ax[j, 2].set_xticks([])

ax[0, 0].set_title("g-band")
ax[0, 1].set_title("r-band")
ax[0, 2].set_title("z-band")

# plt.subplots_adjust(wspace=0, hspace=0)
# plt.tight_layout()
plt.show()

save_path = "../../../ReportFigures/GalsimExampleImages.pdf"
fig.savefig(save_path)
