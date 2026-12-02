import numpy as np
import pandas as pd
from ExternalLibraries.genIAL.genial import Galaxy, IntrinsicAlignment
from astropy.table import Table

ia_ur_cut = 1.32

p_cent = [1.02, -0.41, 3.46, 2.71, 4.28, -2.43]
p_sat = [4.74, 0.43, 5.72, 2.26, 4.27, -3.07]

with open('ia_shape_parameters.csv') as fd:
    shape_params = pd.read_csv(fd, header=0)

    #set color IDs for red and blue in the input table to those used in the galaxy class
    shape_params.loc[shape_params['gal_color'] == 2.0, 'gal_color'] = Galaxy.Color.BLUE.value
    shape_params.loc[shape_params['gal_color'] == 0.0, 'gal_color'] = Galaxy.Color.RED.value

    #put table into format that can be passed to the IA class
    shape_params = shape_params.set_index(['gal_color', 'z', 'mag']).sort_index()[['q_mean', 'r_mean', 'sigma']]


def flux_to_mag_abs(flux_abs):
    h = 0.67
    mag_abs = -2.5 * np.log10(flux_abs) - 48.6 + 5 * np.log10(h)
    return mag_abs


path = "../FlagshipCatalogues/HoffmanSelectionRedOnly.fits"
cat = Table.read(path)
cat = cat.to_pandas()
# cat = cat.sample(frac=0.01, random_state=1)

print(len(cat))

cat['cfht_u_abs_mag'] = flux_to_mag_abs(cat['cfht_u_abs'])
cat['subaru_r_abs_mag'] = flux_to_mag_abs(cat['subaru_r_abs'])

mask_only_centrals_or_satellites = (cat.kind == 0) | (cat.kind == 1)

cat = cat[mask_only_centrals_or_satellites]

# fig, ax = plt.subplots(2, 2, figsize=(7, 7), sharex=True, sharey=True)

# cmap = 'gnuplot'

# lbins = np.linspace(0, 600, 200)

# ax[0, 0].hist2d(cat.x_gal, cat.z_gal, bins=[lbins, lbins], cmap=cmap)
# ax[1, 0].hist2d(cat.x_gal, cat.y_gal, bins=[lbins, lbins], cmap=cmap)
# ax[1, 1].hist2d(cat.z_gal, cat.y_gal, bins=[lbins, lbins], cmap=cmap)
# ax[0, 1].axis('off')
#
# ax[0, 0].set_ylabel('z')
# ax[1, 0].set_ylabel('y')
# ax[1, 0].set_xlabel('x')
# ax[1, 1].set_xlabel('z')
#
# plt.show()

ia_ur = cat['cfht_u_abs_mag'] - cat['subaru_r_abs_mag']

# Apply color cut to define color
ia_color = np.where(
    ia_ur < ia_ur_cut,
    Galaxy.Color.BLUE.value,
    Galaxy.Color.RED.value
).astype('i1')

ia_kind = np.where(
    cat.kind == 0,
    Galaxy.Kind.CENTRAL.value,
    Galaxy.Kind.SATELLITE.value
).astype('i1')

ia = IntrinsicAlignment(shape_params)

cat['q_gal_measured'], cat['s_gal_measured'] = ia.axis_ratio(ia_color, cat['true_redshift_gal'].values,
                                                             cat['subaru_r_abs_mag'].values)

# sq_bins = np.linspace(0, 1, 50)
# plt.hist2d(cat.q_gal_measured, cat.s_gal_measured, bins=sq_bins, cmap='jet')
# plt.plot(sq_bins, sq_bins, c='r')
# plt.axis('square')
# plt.xlabel('q=B/A')
# plt.ylabel('s=C/A')
# plt.show()
#
# sq_bins = np.linspace(0, 1, 50)
# plt.hist2d(cat.q_gal, cat.s_gal, bins=sq_bins, cmap='jet')
# plt.plot(sq_bins, sq_bins, c='r')
# plt.axis('square')
# plt.xlabel('q=B/A')
# plt.ylabel('s=C/A')
# plt.show()
#
# fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))
# ax1.hist(cat.q_gal_measured, histtype='step', bins=50, label='measured')
# ax1.hist(cat.q_gal, histtype='step', bins=50, label='true')
# ax1.legend(fontsize=14)
# ax2.hist(cat.s_gal_measured, histtype='step', bins=50, label='measured')
# ax2.hist(cat.s_gal, histtype='step', bins=50, label='true')
# ax2.legend(fontsize=14)
#
# ax1.set_xlabel('q gal 3D')
# ax2.set_xlabel('s gal 3D')
# plt.show()

cat['a_halo'] = ((cat['ax_halo'] ** 2 + cat['ay_halo'] ** 2 + cat['az_halo'] ** 2) ** 0.5)
cat['c_halo'] = ((cat['cx_halo'] ** 2 + cat['cy_halo'] ** 2 + cat['cz_halo'] ** 2) ** 0.5)

cat['ax_halo'] = (cat['ax_halo'] / cat['a_halo'])
cat['ay_halo'] = (cat['ay_halo'] / cat['a_halo'])
cat['az_halo'] = (cat['az_halo'] / cat['a_halo'])

cat['cx_halo'] = (cat['cx_halo'] / cat['c_halo'])
cat['cy_halo'] = (cat['cy_halo'] / cat['c_halo'])
cat['cz_halo'] = (cat['cz_halo'] / cat['c_halo'])

vg = np.array([
    cat['x_gal'].values,
    cat['y_gal'].values,
    cat['z_gal'].values,
]).T

vh = np.array([
    cat['x_halo'].values,
    cat['y_halo'].values,
    cat['z_halo'].values,
]).T

Ah = np.array([
    cat['ax_halo'].values,
    cat['ay_halo'].values,
    cat['az_halo'].values,
]).T

Ch = np.array([
    cat['cx_halo'].values,
    cat['cy_halo'].values,
    cat['cz_halo'].values,
]).T

Ag, Cg = ia.orientations_v2(ia_kind, vg, vh, Ah, Ch)

cat['sigma'] = ia.misalignment_parameters_v2(
    ia_kind, cat['subaru_r_abs_mag'].values.T, ia_color, cat['true_redshift_gal'].values.T, p_cent, p_sat
)

# fig, ax = plt.subplots(1, 1, figsize=(10, 5))
#
# # bins = np.linspace(0.25, 2.2, 100)
# ax.hist(cat['sigma'], bins=100)
# ax.grid()
# ax.set_xlabel(r'$\sigma_\mathrm{MF}$')
# ax.set_ylabel('Count')
# plt.show()
#
# Ar, Cr = ia.randomize(Ag, Cg, 100*np.ones(len(cat)))
#
# dot = np.dot(Ag, Ar.T)
# plt.hist(dot, bins=50)
# plt.show()
#
# vg = np.array([
#     cat['x_gal'].values,
#     cat['y_gal'].values,
#     cat['z_gal'].values,
# ]).T
#
# Ag = np.array([
#     Ar[:, 0],
#     Ar[:, 1],
#     Ar[:, 2],
# ]).T
#
# Cg = np.array([
#     Cr[:, 0],
#     Cr[:, 1],
#     Cr[:, 2],
# ]).T
#
# qg = cat['q_gal_measured'].values.T
# sg = cat['s_gal_measured'].values.T
#
# cat['eps1_gal_measured'], cat['eps2_gal_measured'] = ia.ellipticity(vg, qg, sg, Ag, Cg)
#
# eps_abs = (cat.eps1_gal ** 2 + cat.eps2_gal ** 2) ** 0.5
# eps_abs_measured = (cat.eps1_gal_measured ** 2 + cat.eps2_gal_measured ** 2) ** 0.5
# cat['q2d_gal'] = (1 - eps_abs) / (1 + eps_abs)
# cat['q2d_gal_measured'] = (1 - eps_abs_measured) / (1 + eps_abs_measured)

# blues = ia_color == Galaxy.Color.BLUE
# reds = ia_color == Galaxy.Color.RED
# fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))
# ax1.hist(cat.iloc[blues].q2d_gal, bins=50, density=True, histtype='step', alpha=0.5, color='b', label='true')
# ax1.hist(cat.iloc[blues].q2d_gal_measured, bins=50, density=True, histtype='step', alpha=0.5, color='k',
#          label='measured')
# ax1.set_title('Blue galaxies', fontsize=14)
# ax1.set_xlabel(r'$q_{2D} = B_{2D} / A_{2D}$')
# ax1.set_ylabel('P')
# ax1.legend(fontsize=14, loc='upper left')
#
# ax2.hist(cat.iloc[reds].q2d_gal, bins=50, density=True, histtype='step', alpha=0.5, color='r', label='true')
# ax2.hist(cat.iloc[reds].q2d_gal_measured, bins=50, density=True, histtype='step', alpha=0.5, color='k',
#          label='measured')
# ax2.set_title('Red galaxies', fontsize=14)
# ax2.set_xlabel(r'$q_{2D} = B_{2D} / A_{2D}$')
# ax2.set_ylabel('P')
# ax2.legend(fontsize=14, loc='upper left')
# plt.tight_layout()
# plt.show()


table = Table.from_pandas(cat)
save_path = f"HoffmanSelectionRedOnly_Calculated.fits"
table.write(save_path, format="fits", overwrite=True)
