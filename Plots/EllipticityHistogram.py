import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

files = ["../Catalogues/LRGCatalogues/HoffmanSelectionRedOnly_GalsimCatalogue_LRG_Low.dat",
         "../Catalogues/LRGCatalogues/HoffmanSelectionRedOnly_GalsimCatalogue_sigma=5_LRG_Low.dat"
         ]
label = ['Normal', r"$\sigma=5$"]

fig, ax = plt.subplots(1, 2, figsize=(15, 8), constrained_layout=True)
for i, files in enumerate(files):
    df = pd.read_csv(files, delimiter='\t')
    # eps = np.sqrt(df['eps1_gal'] ** 2 + df['eps2_gal'] ** 2)
    # q = (1 - eps) / (1 + eps)

    ax[i].hist2d(df['true_redshift_gal'], df['mag_g_galsim'], bins=100)

    # ax.hist(q, bins=40, label=label[i], histtype='step')

    # ax.legend(loc='upper left')
    ax[i].set_xlabel('redshift')
    ax[i].set_ylabel('mag_g')
    # ax[i].set_ylim(ymin=-0.01, ymax=1.01)
    # ax[i].set_xlim(xmin=18, xmax=28)
plt.show()
