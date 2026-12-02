import pandas as pd
from astropy.table import Table

path_LRG = "FilterScripts/LRGCatalogue/HoffmanSelectionRedOnly_GalsimCatalogues_LRG_no_fibre.dat"
path_FS = "FlagshipCataloguesDoubleCheck/HoffmanSelectionRedOnly.fits"

LRG = pd.read_csv(path_LRG, delimiter='\t')
tab = Table.read(path_FS, memmap=True)
FS = tab.to_pandas()

LRG.merge(right=FS,
          on=['halo_id', 'galaxy_id'],
          how='inner')

LRG.to_csv(path_LRG, sep='\t', index=False)
