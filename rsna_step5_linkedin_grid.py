# STEP 5: Build a clean 17-panel grid of the eval images for a LinkedIn post

import pandas as pd
from PIL import Image
import matplotlib.pyplot as plt

eval_set = pd.read_csv('/kaggle/working/eval_set.csv')

fig, axes = plt.subplots(4, 5, figsize=(20, 17))
axes = axes.flatten()

for ax, (_, row) in zip(axes, eval_set.iterrows()):
    img = Image.open(row['image_path'])
    ax.imshow(img, cmap='gray')
    label = row['subtype_label'] if pd.notna(row['subtype_label']) and row['subtype_label'] != 'None' else 'Normal'
    ax.set_title(f"P{row['PatientNumber']}_S{row['SliceNumber']}\n{label}", fontsize=11)
    ax.axis('off')

# Hide unused subplots (17 images in a 4x5 = 20 grid)
for ax in axes[len(eval_set):]:
    ax.axis('off')

plt.suptitle("Evaluation Set: 17 Head CT Slices (Hssayeni et al. dataset)", fontsize=16, y=1.0)
plt.tight_layout()
plt.savefig('/kaggle/working/linkedin_grid.png', dpi=150, bbox_inches='tight', facecolor='white')
plt.show()
print("Saved to /kaggle/working/linkedin_grid.png")
