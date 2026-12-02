from photutils.background import Background2D, MedianBackground
from photutils.segmentation import detect_threshold, detect_sources
from astropy.io import fits
from astropy.stats import SigmaClip
import os
import numpy as np
import pandas as pd

dir_path = "../DesiImageFiles"
columns = []
noise = []

for dir in os.listdir(dir_path):
    # Read and go to filter directory
    band_path = os.path.join(dir_path, dir)
    print('     ')
    print(f'{dir} images')
    band = dir.split('-')[0]
    columns.append(f'{band}-band')
    band = band.capitalize()
    band_noise = []

    for image in os.listdir(band_path):
        # Read and open DESI image
        image_path = os.path.join(band_path, image)

        hdu = fits.open(image_path)
        data = hdu[1].data

        # Initialise bkg estimation
        bkg_estimator = MedianBackground()
        sigma_clip = SigmaClip(sigma=3.0)

        # Add mask to mask out sources
        threshold = detect_threshold(data, n_sigma=2.0)
        segm = detect_sources(data, threshold=threshold, n_pixels=20)
        mask = segm.data > 0

        bkg = Background2D(data, (50, 50), mask=mask, bkg_estimator=bkg_estimator, sigma_clip=sigma_clip)
        band_noise.append(bkg.background_rms_median)

        print(f'The median background noise from photutils: {bkg.background_rms_median:.5e} [nanomaggy]')
    noise.append(band_noise)


def DESItoFS(flux):
    return flux * 10**(-28.44)

df = pd.DataFrame({
    columns[0]: noise[0],
    columns[1]: noise[1],
    columns[2]: noise[2],
    columns[3]: noise[3],
    f'{columns[0]}_mean': np.mean(noise[0]),
    f'{columns[1]}_mean': np.mean(noise[1]),
    f'{columns[2]}_mean': np.mean(noise[2]),
    f'{columns[3]}_mean': np.mean(noise[3]),
    f'{columns[0]}_flagship': DESItoFS(np.mean(noise[0])),
    f'{columns[1]}_flagship': DESItoFS(np.mean(noise[1])),
    f'{columns[2]}_flagship': DESItoFS(np.mean(noise[2])),
    f'{columns[3]}_flagship': DESItoFS(np.mean(noise[3])),
})

save_path = "../../Galsim/GalsimScripts/BackgroundEstimates.dat"
df.to_csv(save_path, sep='\t', index=False)