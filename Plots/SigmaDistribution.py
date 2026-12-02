import matplotlib.pyplot as plt
from astropy.table import Table
import numpy as np

plt.rcParams.update({
    "font.size": 16,  # Default font size
    "axes.titlesize": 18,  # Title
    "axes.labelsize": 18,  # X and Y labels
    "xtick.labelsize": 14,  # X tick labels
    "ytick.labelsize": 14,  # Y tick labels
    "legend.fontsize": 16,
    "figure.titlesize": 24
})

path = "../FlagshipCatalogues/HoffmanSelectionRedOnly.fits"
# path2 = "../../HoffmanSelectionRedOnly_Calculated.fits"
cat = Table.read(path)
# cat2 = Table.read(path2)

centrals = cat[cat['kind'] == 0]
sats = cat[cat['kind'] == 1]

fig, ax = plt.subplots(1, 1, figsize=(10, 5))

bins = np.linspace(0, 2.25, 100)
ax.hist(centrals['sigma'], bins=bins, label='Centrals')
ax.hist(sats['sigma'], bins=bins, label='Satellites')
# ax.hist(sigma2, bins=bins, histtype='step', label='Calculated')
ax.grid()
ax.legend(loc='upper right', ncol=2)
ax.set_xlabel(r'$\sigma_\mathrm{MF}$')
ax.set_ylabel('Count')
ax.set_xlim(xmin=min(bins), xmax=max(bins))
plt.show()
fig.savefig("../../ReportFigures/SigmaDistribution_HoffmanSelection.pdf",
            bbox_inches='tight', pad_inches=0)