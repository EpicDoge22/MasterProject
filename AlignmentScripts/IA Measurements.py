from ExternalLibraries.ellipse_alignment_main.functions.alignment_functions import *
# from Scripts.ellipse_alignment_main.functions.sky_functions import *
# from Scripts.ellipse_alignment_main.functions.visualization_functions import *
from astropy.table import Table

# Read in FS file

if __name__ == "__main__":

    # Loop over Magnitudes
    for L in ['L4']:  #['L1', 'L2', 'L3', 'L4']:
        # Read in data
        path = f'../../FlagshipCatalogues/Flagship{L}.fits'
        data = Table.read(path)

        measure_alignment_spec(data=data, pimax=60,
                               save_path=f'MeasurementRedL/Test_')

# plot_rel_e(results_paths=['MeasurementRedL/L1_',
#                           'MeasurementRedL/L2_',
#                           'MeasurementRedL/L3_',
#                           'MeasurementRedL/L4_'],
#            labels=['L1', 'L2', 'L3', 'L4'],
#            colors=['blue', 'red', 'green', 'black'],
#            e_sep=False)
#
# plot_rel_e(results_paths=['MeasurementRedL/L1_NegEps1_',
#                           'MeasurementRedL/L2_NegEps1_',
#                           'MeasurementRedL/L3_NegEps1_',
#                           'MeasurementRedL/L4_NegEps1_'],
#            labels=['L1', 'L2', 'L3', 'L4'],
#            colors=['blue', 'red', 'green', 'black'],
#            e_sep=False)
#
# plot_rel_e(results_paths=['MeasurementRedL/L1_NegEps2_',
#                           'MeasurementRedL/L2_NegEps2_',
#                           'MeasurementRedL/L3_NegEps2_',
#                           'MeasurementRedL/L4_NegEps2_'],
#            labels=['L1', 'L2', 'L3', 'L4'],
#            colors=['blue', 'red', 'green', 'black'],
#            e_sep=False)
#
# plt.show()
