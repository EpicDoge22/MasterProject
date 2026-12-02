import pandas as pd

file1 = "../Catalogues/GalsimCatalogues/HoffmanSelectionRedOnly_GalsimCatalogue.dat"
file2 = "../Catalogues/GalsimCatalogues/HoffmanSelectionRedOnly_sigma=5_GalsimCatalogue.dat"

df1 = pd.read_csv(file1, delimiter='\t')
df2 = pd.read_csv(file2, delimiter='\t')

df_merged = df1.merge(df2, on=['halo_id', 'galaxy_id'], how='inner', suffixes=('_normal', '_sigma=5'))
df_merged.to_csv("../Catalogues/Overlap/HoffmanSelectionRedOnly_GalsimCatalogues_overlap.dat",
                 sep='\t', index=False)

