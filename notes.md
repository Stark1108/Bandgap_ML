**01_load_data.py**: Script to learn about the dataset.
The data set contains two columns, Organic material compsition and its bandgap(eV).
53% are metals (band gap=0)
Histogram has huge spike, heaped over band gap = 0 around 2500 materials.
And slightly right-skewed between gap = 1eV and 4eV (semiconductor maybe?). Some above 4eV, Insulators.

**02_featurize.py**: Converting the text into numerical features (feature engineering).
Model does not know Ag2O3. So "StrtoComposition" and "ElementProperty" was used.
**Magpie**, this is feature dataset in material informatics, contains elemental properties(atomic weight, electroconductivity). 
StrtoComposition = changes Ag2O3 to (Ag, O) --> Pymatgen Composition object
ElementProperty.form_preset(magpie)= returns 132 columns. 22 elemental ppt. * 6 statistical value (max, min, mode)
Featuriser has this 132 columns. Appends, the descriptors/features to each row in the column "comp"
Data set now contains [4604 rows x 134 columns]
