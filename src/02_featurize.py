"""The model could not understand the chemical composition for ex. SiC
hence, I need to convert it into descriptors (feature engineering).

- StrToComposition = It will convert the string/text into pymatgen COMPOSITION object. This
object understands the chemistry, Fe203, 2 iron atoms and 3 oxygen atoms.
It creates a column called comp and text is converted like this Ag(AuS)2 to (Ag, Au,S)

Magpie is feature data set that has 22 elemental information such as electronegativity, atomic weight etc
featurizer variable will contain numerical features.
ElementProperty will extract 6 statistical information for each element. Hence, 22 *6 = 132 features for each comp row"""

import pandas as pd
from pathlib import Path
from matminer.featurizers.conversions import StrToComposition
from matminer.featurizers.composition import ElementProperty
ROOT = Path(__file__).resolve().parent.parent
def main():

        df = pd.read_pickle(ROOT/"Data"/"raw.pkl") # load the data to avoid repeated download

        # Text is transferred to elemental composition (SiC --> Si, C) into column "comp", pymategen composition object
        df = StrToComposition(target_col_id="comp").featurize_dataframe(df, "composition")

        #Contains 132 columns of elemental properties
        featurizer = ElementProperty.from_preset("magpie")

        #For every row of the column "comp", Magpie calculation is done, converting into features
        df = featurizer.featurize_dataframe(df, "comp", ignore_errors=True)

        before = len(df)
        df = df.dropna()
        print(f"Dropped {before - len(df)} rows that could not be featurized")
        df = df.drop(columns=["comp"]) # comp column has been deleted once 132 columns are appended for each material
        df.to_pickle(ROOT / "Data" / "features.pkl")
        print("Feature table shape:", df.shape)
if __name__=="__main__":
    main()