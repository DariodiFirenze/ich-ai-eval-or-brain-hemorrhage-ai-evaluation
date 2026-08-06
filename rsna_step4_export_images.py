# STEP 4: Copy the 17 eval images into /kaggle/working/eval_images/
# so they can be downloaded as a zip, and print the answer key.

import pandas as pd
import shutil
import os

eval_set = pd.read_csv('/kaggle/working/eval_set.csv')

out_dir = '/kaggle/working/eval_images'
os.makedirs(out_dir, exist_ok=True)

for _, row in eval_set.iterrows():
    src = row['image_path']
    fname = f"P{row['PatientNumber']}_S{row['SliceNumber']}.jpg"
    dst = os.path.join(out_dir, fname)
    shutil.copy(src, dst)

# Zip them up for easy download
shutil.make_archive('/kaggle/working/eval_images', 'zip', out_dir)
print("Zipped to /kaggle/working/eval_images.zip")
print(f"\n{len(eval_set)} images copied. Filenames match this pattern: P<patient>_S<slice>.jpg\n")

print(eval_set[['PatientNumber','SliceNumber','subtype_label']].to_string(index=False))
