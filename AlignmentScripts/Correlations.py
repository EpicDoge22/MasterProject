from astropy.cosmology import FlatLambdaCDM
import sys
import os
import numpy as np
import matplotlib.pyplot as plt
import time
import pandas as pd
from scipy import stats
import math
from astropy.table import Table
import random
from IACorr import make_randoms_lightcone as make_randoms
from IACorr import compute_2p_corr

# Set up cosmology
cosmology = FlatLambdaCDM(H0=67., Om0=0.319, Ob0=0.049)

# Open file
path='/home/nkaijser/PycharmProjects/MasterProject/FlagshipHighMassHaloRed.fits'
dat = Table.read(path, format='fits')
print(len(dat)/10**6)
# Extract galaxies
# k = 4 * 10**5
# random_index = random.sample(range(len(dat)), k=k)

# Convert to pandas df
# dat = dat[random_index]
cat_input = dat.to_pandas()

# Set column names
col_names = ['ra_gal', 'dec_gal', 'r_com', 'eps1_gal', 'eps2_gal', 'weight']
ra,dec,d,g1,g2,w = col_names
redshift= 'true_redshift_gal'

# Set sign convention
cat_input[g1] = -1 * cat_input[g1]
cat_input[g2] = cat_input[g2]

# Add weights to real galaxies
cat_input['weight'] = np.ones(len(cat_input))

# Compute randoms
random_cat = make_randoms(cat_input[ra], cat_input[dec], cat_input[redshift], len(cat_input) * 10, col_names=[ra,dec,redshift])

# plt.figure()
# plt.scatter(random_cat[ra], random_cat[dec],s=1)
# plt.scatter(cat_input[ra], cat_input[dec], s=1)
# plt.show()

plt.figure()
plt.hist(cat_input[redshift],100,histtype='step',density=True,label='positions')
plt.hist(random_cat[redshift],100,histtype='step',density=True,label='Random positions',lw=2,alpha=0.5,color='C0')
plt.xlabel(redshift)
plt.ylabel('n')
plt.legend()


plt.figure()
plt.hist(np.sin(np.deg2rad(cat_input[dec])),100,histtype='step',density=True,label='positions')
plt.hist(np.sin(np.deg2rad(random_cat[dec])),100,histtype='step',density=True,label='Random positions',lw=2,alpha=0.5,color='C0')
plt.xlabel('sin('+dec+')')
plt.ylabel('n')
plt.legend()

plt.figure()
plt.hist(cat_input[ra],100,histtype='step',density=True,label='positions')
plt.hist(random_cat[ra],100,histtype='step',density=True,label='Random positions',lw=2,alpha=0.5,color='C0')
plt.xlabel(ra)
plt.ylabel('n')
plt.legend()
plt.show()

# Compute comoving distance
cat_input.loc[:,d] = cosmology.comoving_distance(cat_input[redshift]).value
random_cat[d]= cosmology.comoving_distance(random_cat[redshift]).value

# parameters related with bins
nbins = 10 # number of radial bins
rmin = 0.2 # minimum value for rp (r in case of the quadrupole)
rmax = 50. # maximum value for rp (r in case of the quadrupole)
pi_max = 5. # maximum value along l.o.s. (Pi)
npi = 5 # number of bins in Pi
mubins = 10 # number of bins in mu

# Related to JK patches
NPatches = int(nbins**(3./2.))
# print('Number of patches',NPatches)
# Other configuration parameters
ncores = 4 # Number of cores to run in parallel
slop = 0. # Resolution for treecorr
box = False # Indicates if the data corresponds to a box, otherwise it will assume a lightcone
exact_position = True # Indicates if the coordinates are exactly provided (e.g. simulated data
# without any error added in the position). Otherwise it will assume that the positions are not
# exact and will use ra, dec to match the catalogues. If this parameter is set as True, it
# will neglect box and it will set it as False
sky_threshold = 1.0 # Threshold for matching the catalogues in arcsecond, used if exact_position
#is set to True.
grid_resolution = 50 # Resolution of the grid used to compute the quadrupole, a lower number will
#speed up the computation but reaches to larger radial distances.

# Make configuration input
config = {'col_names': col_names,
          'nbins': nbins,
          'rmin': rmin,
          'rmax': rmax,
          'pi_max': pi_max,
          'npi': npi,
          'grid_resolution': grid_resolution,
          'mubins': mubins,
          'NPatches': NPatches,
          'ncores': ncores,
          'slop': slop,
          'box': box,
          'exact_position': exact_position,
          'sky_threshold': sky_threshold,
         }

# Initialise
corr = compute_2p_corr(cat_input, cat_input, random_cat, random_cat, config)
t1 =  time.time()
corr.compute_wgg()

print((time.time()-t1)/60)

t2 = time.time()
corr.compute_wgp()
print((time.time()-t2)/60)
fig, ax = plt.subplots(1,2,figsize=(8,4))

ax[0].errorbar(corr.wgg.rp,corr.wgg.xip,yerr=corr.wgg.std_from_cov,label=r'$w_{gg}$ - auto',c='lightcoral')
ax[1].errorbar(corr.wgp.rp,corr.wgp.xip,yerr=corr.wgp.std_from_cov,label=r'$w_{g+}$',c='C3')
ax[0].set_xscale('log')
ax[0].set_yscale('log')
ax[1].set_xscale('log')
ax[0].set_ylabel(r'$w[Mpc/h]$',fontsize=14)
ax[0].set_xlabel(r'$r(_p) [Mpc/h]$',fontsize=14)
ax[1].set_xlabel(r'$r(_p) [Mpc/h]$',fontsize=14)
ax[0].legend(frameon=False,loc=1)
ax[1].legend(frameon=False,loc=1)
plt.show()