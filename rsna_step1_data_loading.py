# STEP 1 (revised): Load labels for the Hssayeni CT hemorrhage dataset

import pandas as pd
import numpy as np
import os

DATA_DIR = "/kaggle/input/datasets/vbookshelf/computed-tomography-ct-images/computed-tomography-images-for-intracranial-hemorrhage-detection-and-segmentation-1.0.0"

# Load the hemorrhage diagnosis labels
labels_path = os.path.join(DATA_DIR, "hemorrhage_diagnosis.csv")
df = pd.read_csv(labels_path)

print(df.shape)
print(df.columns.tolist())
print(df.head(10))

# Check the README for exact column meanings and image-to-row mapping
readme_path = os.path.join(DATA_DIR, "README.txt")
with open(readme_path) as f:
    print(f.read())
