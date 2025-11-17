
# Example plotting script
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from pathlib import Path

df = pd.read_csv('xrf_laterite_samples.csv')
outdir = Path('plots')
outdir.mkdir(exist_ok=True)
# generate the same plots saved in this folder
# (map, boxplot, correlation, PCA)
