# STEP 2: Link image files to the CSV labels, verify counts, preview a few images

import pandas as pd
import numpy as np
import os
from PIL import Image
import matplotlib.pyplot as plt

DATA_DIR = "/kaggle/input/datasets/vbookshelf/computed-tomography-ct-images/computed-tomography-images-for-intracranial-hemorrhage-detection-and-segmentation-1.0.0"
IMG_DIR = os.path.join(DATA_DIR, "Patients_CT")

df = pd.read_csv(os.path.join(DATA_DIR, "hemorrhage_diagnosis.csv"))

# Build the expected image path for each row.
# Based on the earlier os.walk output, files live at:
# Patients_CT/<patient, zero-padded to 3 digits>/<window>/<slice>.jpg
# We'll use the "brain" window (standard for hemorrhage reading) as the primary image.
def build_path(row, window="brain"):
    patient_str = str(row['PatientNumber']).zfill(3)
    return os.path.join(IMG_DIR, patient_str, window, f"{row['SliceNumber']}.jpg")

df['image_path'] = df.apply(build_path, axis=1)

# Check how many actually exist on disk
df['exists'] = df['image_path'].apply(os.path.exists)
print("Total rows:", len(df))
print("Images found:", df['exists'].sum())
print("Images missing:", (~df['exists']).sum())

if (~df['exists']).any():
    print("\nExample missing path:")
    print(df.loc[~df['exists'], 'image_path'].iloc[0])

# Preview a handful of images: some with hemorrhage, some without
found_df = df[df['exists']]
sample_pos = found_df[found_df['No_Hemorrhage'] == 0].sample(min(3, (found_df['No_Hemorrhage']==0).sum()), random_state=42)
sample_neg = found_df[found_df['No_Hemorrhage'] == 1].sample(min(3, (found_df['No_Hemorrhage']==1).sum()), random_state=42)
sample = pd.concat([sample_pos, sample_neg])

fig, axes = plt.subplots(2, 3, figsize=(12, 8))
for ax, (_, row) in zip(axes.flatten(), sample.iterrows()):
    img = Image.open(row['image_path'])
    ax.imshow(img, cmap='gray')
    label = "Hemorrhage" if row['No_Hemorrhage'] == 0 else "Normal"
    ax.set_title(f"P{row['PatientNumber']} S{row['SliceNumber']} - {label}")
    ax.axis('off')
plt.tight_layout()
plt.savefig('/kaggle/working/sample_preview.png')
plt.show()
