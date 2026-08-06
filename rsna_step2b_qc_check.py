# STEP 2b: Broader QC check - more hemorrhage-labeled slices across patients,
# plus a look at slice numbering per patient to check for level mismatches

import pandas as pd
import numpy as np
import os
from PIL import Image
import matplotlib.pyplot as plt

DATA_DIR = "/kaggle/input/datasets/vbookshelf/computed-tomography-ct-images/computed-tomography-images-for-intracranial-hemorrhage-detection-and-segmentation-1.0.0"
IMG_DIR = os.path.join(DATA_DIR, "Patients_CT")

df = pd.read_csv(os.path.join(DATA_DIR, "hemorrhage_diagnosis.csv"))

def build_path(row, window="brain"):
    patient_str = str(row['PatientNumber']).zfill(3)
    return os.path.join(IMG_DIR, patient_str, window, f"{row['SliceNumber']}.jpg")

df['image_path'] = df.apply(build_path, axis=1)
df['exists'] = df['image_path'].apply(os.path.exists)
found_df = df[df['exists']]

# How many slices per patient, and what's the slice number range?
# This tells us whether slice 1 = top of head or bottom of head/neck for this dataset.
per_patient = found_df.groupby('PatientNumber')['SliceNumber'].agg(['min','max','count'])
print(per_patient.head(15))

# Pull a larger, more varied sample of hemorrhage-labeled slices -
# prioritize patients with the LARGEST bleeds by picking slices where
# multiple subtype columns might overlap, and pick from the MIDDLE of
# each patient's slice range rather than edge slices (edges are more
# likely to be skull base/vertex, not mid-brain).
hem_df = found_df[found_df['No_Hemorrhage'] == 0].copy()

# Rank each hemorrhage slice by how close it is to the middle of that patient's scan
patient_ranges = found_df.groupby('PatientNumber')['SliceNumber'].agg(['min','max'])
hem_df = hem_df.merge(patient_ranges, on='PatientNumber')
hem_df['mid'] = (hem_df['min'] + hem_df['max']) / 2
hem_df['dist_from_mid'] = (hem_df['SliceNumber'] - hem_df['mid']).abs()

sample_hem = hem_df.sort_values('dist_from_mid').drop_duplicates('PatientNumber').head(9)

fig, axes = plt.subplots(3, 3, figsize=(14, 14))
for ax, (_, row) in zip(axes.flatten(), sample_hem.iterrows()):
    img = Image.open(row['image_path'])
    ax.imshow(img, cmap='gray')
    subtypes = [c for c in ['Intraventricular','Intraparenchymal','Subarachnoid','Epidural','Subdural']
                if row[c] == 1]
    ax.set_title(f"P{row['PatientNumber']} S{row['SliceNumber']}\n{','.join(subtypes) if subtypes else '?'}",
                 fontsize=9)
    ax.axis('off')
plt.tight_layout()
plt.savefig('/kaggle/working/qc_hemorrhage_midslices.png')
plt.show()

print("\nSubtype counts among hemorrhage-positive rows:")
print(hem_df[['Intraventricular','Intraparenchymal','Subarachnoid','Epidural','Subdural']].sum())
