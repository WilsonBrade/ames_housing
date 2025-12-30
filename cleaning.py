# =============================
# 1. Imports
# =============================
import pandas as pd
import numpy as np

# =============================
# 2. Chargement des données
# =============================
df = pd.read_csv("data/ames_Housing_Data.csv")

# =============================
# 3. Inspection rapide 
# =============================
print(df.shape)
print(df.isna().sum().sort_values(ascending=False).head(15))

# =============================
# 4. Suppression des doublons
# =============================
df.drop_duplicates(inplace=True)

# =============================
# 5. Gestion des valeurs manquantes
# =============================

# A. NA = absence réelle → "None"
cols_none = [
    'Alley','Mas Vnr Type','Fireplace Qu','Garage Type','Garage Finish',
    'Garage Qual','Garage Cond','Bsmt Qual','Bsmt Cond','Bsmt Exposure',
    'BsmtFin Type 1','BsmtFin Type 2','Pool QC','Fence','Misc Feature'
]

for col in cols_none:
    if col in df.columns:
        df[col] = df[col].fillna("None")

# B. NA numériques = 0
cols_zero = [
    'Mas Vnr Area','BsmtFin SF 1','BsmtFin SF 2','Bsmt Unf SF',
    'Total Bsmt SF','Bsmt Full Bath','Bsmt Half Bath',
    'Garage Yr Blt','Garage Cars','Garage Area','Pool Area'
]

for col in cols_zero:
    if col in df.columns:
        df[col] = df[col].fillna(0)

# C. Lot Frontage → médiane par quartier
if 'Lot Frontage' in df.columns:
    df['Lot Frontage'] = df.groupby('Neighborhood')['Lot Frontage'] \
                            .transform(lambda x: x.fillna(x.median()))

# =============================
# 6. Correction des types
# =============================

# Colonnes numériques entières
int_cols = [
    'Overall Qual','Overall Cond','Year Built','Year Remod/Add',
    'Yr Sold','Mo Sold'
]

for col in int_cols:
    if col in df.columns:
        df[col] = df[col].astype(int)

# Colonnes catégorielles
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].astype('category')

# =============================
# 7. Gestion des valeurs aberrantes (outliers)
# =============================

# Seuils standards pour Ames Housing
df = df[df['Gr Liv Area'] < 4500]
df = df[df['SalePrice'] < 700000]

# =============================
# 8. Création d'indicateurs propres (pour analyse)
# =============================

df['Total_Surface'] = (
    df['Gr Liv Area']
    + df['Total Bsmt SF']
    + df['Garage Area']
)

df['Age'] = df['Yr Sold'] - df['Year Built']
df['Age_Renov'] = df['Yr Sold'] - df['Year Remod/Add']

df['Equipements'] = (
    (df['Fireplaces'] > 0).astype(int)
    + (df['Wood Deck SF'] > 0).astype(int)
    + (df['Pool Area'] > 0).astype(int)
    + (df['Screen Porch'] > 0).astype(int)
)

# =============================
# 9. Vérification finale
# =============================
print("\n=== Vérification finale ===")
print(df.isna().sum().sort_values(ascending=False).head(10))
print(df.info())

# =============================
# 10. Sauvegarde 
# =============================
df.to_csv("ames_cleaned.csv", index=False)

print("\nNettoyage terminé. Dataset prêt pour l'analyse.")
