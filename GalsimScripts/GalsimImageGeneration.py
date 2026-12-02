import os
from astropy.io import fits
import galsim
import numpy as np
import pandas as pd


# Open and read in estimated bkg noise
bkg = pd.read_csv('BackgroundEstimates.dat', delimiter='\t')

# Define magnification
def magnification(gamma1, gamma2, kappa):
    a = 1-kappa
    b = gamma1 * gamma1
    c = gamma2 * gamma2
    d = a*a - b - c
    return 1/d

# Define bands
bands = ['g','r','z']
psf_size = [1.5324457, 1.2098188, 1.1920115] # Should be FWHM

# # Open Fibre Catalogue
filename = f'../FlagshipCatalogues/SmallFlagshipFiltered_5000.fits'
hdul = fits.open(filename, ignore_missing_simple=True)
data = hdul[1].data

for i in range(len(bands)):

    # Extract band
    band = bands[i]

    # Extract PSF size
    fwhm_psf = psf_size[i]

    # Set pixel scale
    pixel_scale = 0.262  # arcsec / pixel

    # Make image list
    images = []

    # Loop of galaxies
    for galaxy in data:

        # First construct PSF
        # Fibre flux definition: Predicted z-band flux within a fiber of diameter 1.5 arsec from this object in 1 arcsec Gaussian seeing
        # So make Gaussian PSF with 1 arcsec seeing i.e. fwhm is 1
        seeing = 1 # arcsec
        psf = galsim.Gaussian(flux=1., fwhm=fwhm_psf)

        # Construct disk and bulge
        n_bulge, re_bulge = galaxy['bulge_nsersic'], galaxy['bulge_r50']
        n_disk, rs_disk = galaxy['disk_nsersic'], galaxy['disk_scalelength']

        bulge = galsim.Sersic(n_bulge, half_light_radius=re_bulge)
        disk = galsim.Sersic(n_disk, scale_radius=rs_disk)

        # Apply shape to galaxy to bulge and disk
        q_bulge, q_disk, beta_disk = galaxy['bulge_axis_ratio'], galaxy['disk_axis_ratio'], galaxy['disk_angle']
        bulge_shape = galsim.Shear(q=q_bulge, beta=0 * galsim.degrees)
        disk_shape = galsim.Shear(q=q_disk, beta=beta_disk * galsim.degrees)

        bulge = bulge.shear(bulge_shape)
        disk = disk.shear(disk_shape)

        # Construct galaxy
        f = galaxy['bulge_fraction']
        gal = f * bulge + (1 - f) * disk

        # Set flux of teh galaxy
        flux = galaxy[f'blanco_decam_{band}_el_model3_ext']
        gal = gal.withFlux(flux)

        # Calculate magnification
        gamma1, gamma2, kappa = galaxy['gamma1'], galaxy['gamma2'], galaxy['kappa']
        mu = magnification(gamma1, gamma2, kappa)

        # Apply shear and magnification to galaxy
        gal = gal.shear(g1=gamma1, g2=gamma2)
        gal = gal.magnify(mu)

        # Convolve galaxy and psf
        final = galsim.Convolve([gal, psf])

        # Determine image dimensions based on half-light radius of bulge
        r_max = 5 * re_bulge + 10               # arcsec
        im_size = np.ceil(r_max / pixel_scale)           # pixel

        # Draw the image
        image = galsim.ImageF(im_size, im_size)
        final.drawImage(image, scale=pixel_scale)

        # Add estimated bkg noise so subimage
        noise = galsim.GaussianNoise(sigma=bkg[f'{band}-band_flagship'][0])
        image.addNoise(noise)

        # Add to image list
        images.append(image)

        print('Galaxy Done')

    # Save Multi-HDU image
    file_name=f'GalsimImages/SmallFlagship_Galsim_{band}_band_5000.fits'
    galsim.fits.writeMulti(images, file_name)

    print('Band Done')
