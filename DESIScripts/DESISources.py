import random
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm


# Read in DESI catalogue
hdu = fits.open('../DesiCatalogues/sweep-000m005-010p000.fits')
data = hdu[1].data

# Apply DESI masks
maskbits = data['MASKBITS']
fitbits = data['FITBITS']
anymask_z = data['ANYMASK_Z']
data_mask = (maskbits == 0) & (fitbits == 0) & (anymask_z == 0)

data = data[data_mask]

# Filter on SER types only
mask_type = (data['TYPE']=='SER')
data = data[mask_type]

# set bands
bands = ['g', 'r', 'z']
mag_max = [21,21,21] #18
# mag_max = 22 #[]

# Make list to append sources
sources_list = []

# Plot the pixel coordinates and DESI image
# fig, ax = plt.subplots(1, 3, figsize=(15, 4), tight_layout=True)

for i in range(3):
    band = bands[i]

    # Take only the brightest objects
    flux = data[f'FLUX_{band.capitalize()}']
    mag = 22.5 - 2.5 * np.log10(flux)
    mask = (mag < mag_max[i])
    data_masked = data[mask]

    # Read in DESI image data
    hdu2 = fits.open(f'DesiImageFiles/{band}-band/legacysurvey-0001m002-image-{band}.fits.fz')
    data2 = hdu2[1].data
    wcs2 = WCS(hdu2[1].header)

    # Extract catalogue Ra and Dec
    Ra = data_masked['RA']
    Dec = data_masked['DEC']

    # Filter on coordinates from the frames
    frame1 = [0.1 - 0.25/2, 0.1 + 0.25/2, -0.2 - 0.25/2, -0.2 + 0.25/2]

    # Mask out sources outside images
    coord_mask = (Ra > frame1[0]) & (Ra < frame1[1]) & (Dec > frame1[2]) & (Dec < frame1[3])

    data_masked = data_masked[coord_mask]

    # Extract filtered Ra en Dec
    Ra = data_masked['RA']
    Dec = data_masked['DEC']
    flux = data_masked[f'FLUX_{band.capitalize()}']

    # Plot overlap
    # plt.scatter(Ra, Dec)
    # plt.plot([frame1[0], frame1[1]], [frame1[2], frame1[2]], color='black')
    # plt.plot([frame1[0], frame1[1]], [frame1[3], frame1[3]], color='black')
    # plt.plot([frame1[0], frame1[0]], [frame1[2], frame1[3]], color='black')
    # plt.plot([frame1[1], frame1[1]], [frame1[2], frame1[3]], color='black')
    # plt.show()

    frame='icrs'
    # Convert Ra,Dec coords to pixel coords
    skycoords = SkyCoord(ra=Ra, dec=Dec, unit='deg', frame=frame)
    coords_pixel = wcs2.world_to_pixel(skycoords)

    # Filter on image dimensions
    xmin, xmax, ymin, ymax = 0, 3600, 0, 3600 # All images are 3600x3600
    pixel_mask = (coords_pixel[0] > xmin) & (coords_pixel[0] < xmax) & (coords_pixel[1] > ymin) & (coords_pixel[1] < ymax)
    data_masked = data_masked[pixel_mask]

    # Recalculate (Ra, Dec) coords
    # Ra = data_masked['RA']
    # Dec = data_masked['DEC']
    #
    # skycoords = SkyCoord(ra=Ra, dec=Dec, unit='deg', frame=frame)
    # coords_pixel = wcs2.world_to_pixel(skycoords)


    # Plot images and sources
    # ax[i].imshow(data2, origin='lower', cmap='Greys', norm=LogNorm())
    # ax[i].scatter(coords_pixel[0], coords_pixel[1], marker='.', rasterized=True, color='black')
    # ax[i].set_title(f'{band}-band with {len(data_masked)} sources')

    # Append sources per band
    sources_list.append(data_masked)

# plt.show()

# Create source list
# Order: Ra, Dec, g_flux, r_flux, z_flux
sources_overlap_list = []

# Find coordinates of common sources
for i in range(len(sources_list[0])):
    source = sources_list[0][i]
    ID = source['OBJID']

    ID2 = sources_list[1]['OBJID']
    ID3 = sources_list[2]['OBJID']

    if ID in ID2 and ID in ID3:
        sources_overlap_list.append(source)

# Randomly select 10 sources from overlap list
sources_overlap_list = random.sample(sources_overlap_list, 10)

# Now make new fits files over the sources
# One fits file per source
for source in sources_overlap_list:

    # Extract (Ra, Dec)
    Ra = source['RA']
    Dec = source['DEC']

    # Extract ID
    ID = source['OBJID']

    # Set borders for cut-out
    delta_x, delta_y = 30, 30 # Pixels

    # Set up sliced data list
    data_sliced_list = []

    # Loop over bands
    for band in bands:

        # Open band file
        hdu3 = fits.open(f'DesiImageFiles/{band}-band/legacysurvey-0001m002-image-{band}.fits.fz')
        data3 = hdu3[1].data
        wcs3 = WCS(hdu3[1].header)

        # Convert (Ra, Dec) to pixels
        skycoords3 = SkyCoord(ra=Ra, dec=Dec, unit='deg')
        Ra_pix, Dec_pix = wcs3.world_to_pixel(skycoords3)

        # Set min and max dimensions for slices
        Ra_min = int(np.floor(Ra_pix - delta_x))
        Ra_max = int(np.floor(Ra_pix + delta_x))
        Dec_min = int(np.floor(Dec_pix - delta_y))
        Dec_max = int(np.floor(Dec_pix + delta_y))

        # Make slice
        data_slice = data3[Dec_min:Dec_max, Ra_min:Ra_max]

        # Plot the cut-outs
        # fig, ax = plt.subplots(1,1, figsize=(4,4), tight_layout=True)
        # ax.imshow(data_slice, origin='lower', cmap='Greys')
        # ax.set_title(f'{band}-band ID:{ID}')
        # plt.show()

        # Append data
        data_sliced_list.append(data_slice)

    # Create fits file
    primary_hdu = fits.PrimaryHDU()

    # Extract relevant parameters to make BinTable
    # We need TYPE, RA, DEC, FLUX_G, FLUX_R, FLUX_Z, SHAPE_R, SHAPE_E1, SHAPE_E2, SERSIC
    # They format in 3A, D, D, E, E, E,E, E, E, E
    type = np.array([source['TYPE']])
    Ra = np.array([source['RA']])
    Dec = np.array([source['DEC']])
    flux_g = np.array([source['FLUX_G']])
    flux_r = np.array([source['FLUX_R']])
    flux_z = np.array([source['FLUX_Z']])
    Re = np.array([source['SHAPE_R']])
    e1 = np.array([source['SHAPE_E1']])
    e2 = np.array([source['SHAPE_E2']])
    N = np.array([source['SERSIC']])
    PSF_G = np.array([source['PSFSIZE_G']])
    PSF_R = np.array([source['PSFSIZE_R']])
    PSF_Z = np.array([source['PSFSIZE_Z']])

    type_col = fits.Column(name='TYPE', format='3A', array=type)
    Ra_col = fits.Column(name='RA', format='D',array=Ra)
    Dec_col = fits.Column(name='DEC', format='D',array=Dec)
    flux_g_col = fits.Column(name='FLUX_G', format='E',array=flux_g)
    flux_r_col = fits.Column(name='FLUX_R', format='E',array=flux_r)
    flux_z_col = fits.Column(name='FLUX_Z', format='E',array=flux_z)
    Re_col = fits.Column(name='SHAPE_R', format='E',array=Re)
    e1_col = fits.Column(name='SHAPE_E1', format='E',array=e1)
    e2_col = fits.Column(name='SHAPE_E2', format='E',array=e2)
    N_col = fits.Column(name='SERSIC', format='E',array=N)
    PSF_G_col = fits.Column(name='PSFSIZE_G', format='E',array=PSF_G)
    PSF_R_col = fits.Column(name='PSFSIZE_R', format='E',array=PSF_R)
    PSF_Z_col = fits.Column(name='PSFSIZE_Z', format='E',array=PSF_Z)

    coldefs = fits.ColDefs([type_col, Ra_col, Dec_col, flux_g_col, flux_r_col, flux_z_col, Re_col,
                            e1_col, e2_col, N_col, PSF_G_col, PSF_R_col, PSF_Z_col])
    data_hdu = fits.BinTableHDU.from_columns(coldefs)

    # Complie image HDU
    g_image_hdu = fits.ImageHDU(data=data_sliced_list[0], name='g-band')
    r_image_hdu = fits.ImageHDU(data=data_sliced_list[1], name='r-band')
    z_image_hdu = fits.ImageHDU(data=data_sliced_list[2], name='z-band')
    hdul = fits.HDUList([primary_hdu,data_hdu, g_image_hdu, r_image_hdu, z_image_hdu])
    hdul.writeto(f'DESISources/Source_{ID}.fits', overwrite=True)




