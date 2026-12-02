from ExternalLibraries.ellipse_alignment_main.functions.visualization_functions import *

plot_rel_e(results_paths=[
    "C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\Master Project\\MasterProject\\Alignments\\RelativeEllipticity\\HoffmanSelection_High_",
    "C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\Master Project\\MasterProject\\Alignments\\RelativeEllipticity\\HoffmanSelection_Mid_",
    "C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\Master Project\\MasterProject\\Alignments\\RelativeEllipticity\\HoffmanSelection_Low_",
"C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\Master Project\\MasterProject\\Alignments\\RelativeEllipticity\\HoffmanSelection_High_sigma=5_",
"C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\Master Project\\MasterProject\\Alignments\\RelativeEllipticity\\HoffmanSelection_Mid_sigma=5_",
"C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\Master Project\\MasterProject\\Alignments\\RelativeEllipticity\\HoffmanSelection_Low_sigma=5_",],
    labels=['High Luminosity', 'Mid Luminosity', 'Low Luminosity', 'High Luminosity', 'Mid Luminosity', 'Low Luminosity'],
    colors=['black', 'blue', 'red', 'black', 'blue', 'red'],
    e_sep=False,
    linestyle=["solid", "solid", "solid", "dashed", "dashed", "dashed"],
    save_path="../../ReportFigures/RelativeEllipticityHoffmanSelection.pdf")


plt.show()
