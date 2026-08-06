# STEP 3: Build a small, balanced evaluation subset to send to the AI models

import pandas as pd
import numpy as np
import os

DATA_DIR = "/kaggle/input/datasets/vbookshelf/computed-tomography-ct-images/computed-tomography-images-for-intracranial-hemorrhage-detection-and-segmentation-1.0.0"
IMG_DIR = os.path.join(DATA_DIR, "Patients_CT")

df = pd.read_csv(os.path.join(DATA_DIR, "hemorrhage_diagnosis.csv"))

def build_path(row, window="brain"):
    patient_str = str(row['PatientNumber']).zfill(3)
    return os.path.join(IMG_DIR, patient_str, window, f"{row['SliceNumber']}.jpg")

df['image_path'] = df.apply(build_path, axis=1)
df['exists'] = df['image_path'].apply(os.path.exists)
found_df = df[df['exists']].copy()

# Pick mid-scan slices per patient (avoids skull base/vertex, as we saw earlier)
patient_ranges = found_df.groupby('PatientNumber')['SliceNumber'].agg(['min','max'])
found_df = found_df.merge(patient_ranges, on='PatientNumber')
found_df['mid'] = (found_df['min'] + found_df['max']) / 2
found_df['dist_from_mid'] = (found_df['SliceNumber'] - found_df['mid']).abs()
mid_slices = found_df.sort_values('dist_from_mid').drop_duplicates('PatientNumber')

subtype_cols = ['Intraventricular','Intraparenchymal','Subarachnoid','Epidural','Subdural']

# One mid-slice per patient, one hemorrhage subtype label (or "None")
mid_slices['subtype_label'] = mid_slices[subtype_cols].apply(
    lambda r: '+'.join([c for c in subtype_cols if r[c]==1]) or 'None', axis=1
)

# Build eval set: aim for ~5 normal + a handful from each subtype present, ~25 total
normal_pool = mid_slices[mid_slices['No_Hemorrhage']==1]
hem_pool = mid_slices[mid_slices['No_Hemorrhage']==0]

eval_rows = []
eval_rows.append(normal_pool.sample(min(5, len(normal_pool)), random_state=42))

for subtype in subtype_cols:
    pool = hem_pool[hem_pool[subtype]==1]
    if len(pool) > 0:
        eval_rows.append(pool.sample(min(4, len(pool)), random_state=42))

eval_set = pd.concat(eval_rows).drop_duplicates(subset=['PatientNumber','SliceNumber'])
eval_set = eval_set[['PatientNumber','SliceNumber','image_path','No_Hemorrhage','subtype_label'] + subtype_cols]

print(f"Eval set size: {len(eval_set)}")
print(eval_set[['PatientNumber','SliceNumber','subtype_label']])

eval_set.to_csv('/kaggle/working/eval_set.csv', index=False)
print("\nSaved to /kaggle/working/eval_set.csv")
