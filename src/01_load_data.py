from pathlib import Path
import matplotlib.pyplot as plt
from matminer.datasets import load_dataset

ROOT = Path(__file__).resolve().parent.parent
(ROOT / "Data").mkdir(exist_ok=True)
(ROOT / "figures").mkdir(exist_ok=True)

df= load_dataset("matbench_expt_gap") # loading data
# Learning about data
print("numer of rows and columns:", df.shape)
n_metals = (df["gap expt"]==0).sum()
print(f" Non_metals: {n_metals} Percentage: {100 * n_metals/len(df):.2f}%")
non_metals = (df["gap expt"]!=0).sum()
print(f" Non_metals: {non_metals} Percentage: {100 * non_metals/len(df):.2f}%")

#saving the data and plotting for visualisation
df.to_pickle(ROOT / "Data" / "raw.pkl")
fig,ax = plt.subplots(figsize = (7,4))
plt.hist(df["gap expt"], bins=60, edgecolor="black")
plt.xlabel("Experimental band gap (eV)")
plt.ylabel("Number of materials")
plt.title("Distribution of experimental band gaps")
plt.savefig(ROOT / "figures" / "gap_distribution.png", dpi=200, bbox_inches="tight")
plt.close()

