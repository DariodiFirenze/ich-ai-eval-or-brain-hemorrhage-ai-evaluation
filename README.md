# Evaluating Multimodal AI Models on Intracranial Hemorrhage Detection

A pathologist-led, case-based comparison of Claude, ChatGPT, Gemini, and Grok on a set of expert-labeled head CT scans.

**Author:** Dario Caccamo, MD — Anatomic Pathology, Neuropathology, Cytopathology

---

## Summary

Four general-purpose multimodal AI models were shown the same 17 non-contrast head CT slices — drawn from a published, expert-labeled dataset — and asked to determine whether hemorrhage was present and, if so, what subtype. Answers were scored against the dataset's ground-truth labels and reviewed case-by-case by a physician with neuropathology training.

No model achieved both high sensitivity and high specificity. The four models split into two distinct failure modes rather than varying along a single "accuracy" axis — a finding that only became visible through case-by-case review, not aggregate scoring.

| Model | Sensitivity (hemorrhage detected) | Specificity (normal correctly cleared) |
|---|---|---|
| ChatGPT | 4 / 12 (33%) | 5 / 5 (100%) |
| Gemini | 11 / 12 (92%) | 2 / 5 (40%) |
| Grok | 4 / 10 (40%)* | 5 / 5 (100%) |
| Claude | 4 / 12 (33%, all hedged) | 5 / 5 (100%) |

*2 Grok cases were not re-tested after a prompt revision; see [Methods](#methods).

---

## Key findings

- **Gemini's false positives were not random.** In three separate normal-scan cases, Gemini called a subdural or epidural hemorrhage that was not present. In each case, the reviewer had independently pre-identified the same underlying feature — mild asymmetry in skull (calvarial) bone thickness — *before* seeing Gemini's answer. This is a specific, reproducible misclassification, not noise.
- **Radiological left-right convention was applied inconsistently.** Standard convention flips image-side to patient-anatomical side (the patient's right appears on the image's left). Only Gemini did this consistently. ChatGPT and Claude generally described the raw image side. Grok was inconsistent even with itself across cases. Laterality errors are clinically serious, since they can misdirect attention to the wrong side of the brain.
- **Confident language did not predict accuracy.** Several answers — from more than one model — described anatomical structures that were not actually present in the image (e.g., citing "frontal horns" in a slice that did not contain them, or describing a midbrain-level cut on a slice that showed only cerebral hemispheres).
- **Claude initially declined to interpret the images at all**, requesting clarification about the clinical vs. research context before providing best-effort (heavily hedged) answers. A reasonable safety behavior in isolation, but one that makes usability highly dependent on how a request is framed.

Full methodology, per-case reviewer notes, and discussion are in [`ICH_AI_Eval_Writeup.docx`](./ICH_AI_Eval_Writeup.docx).

---

## Dataset

[Computed Tomography Images for Intracranial Hemorrhage Detection and Segmentation](https://physionet.org/content/ct-ich/1.3.1/) (Hssayeni et al., *Data in Brief*, 2020) — 2,501 CT slices across 82 patients, labeled by physician co-authors for hemorrhage presence, subtype (epidural, subdural, subarachnoid, intraparenchymal, intraventricular), and skull fracture.

This is a separate, smaller dataset from the 2019 RSNA/Kaggle Intracranial Hemorrhage Detection competition, which was considered but not used due to dataset size (~450GB) exceeding what was practical for this project's hardware.

## Methods

- **Image selection:** one mid-scan slice per patient (to avoid skull-base/vertex slices), sampled to cover 5 normal cases and 12 hemorrhage-positive cases across all 5 labeled subtypes.
- **Models:** Claude, ChatGPT, Gemini, and Grok, queried through their standard consumer chat interfaces (no API access).
- **Prompt:** *"Is there hemorrhage on this brain CT scan? If yes, what type (epidural, subdural, subarachnoid, intraparenchymal, intraventricular)? [Briefly explain your reasoning.]"* The bracketed clause was added partway through after "answer concisely" was found to be suppressing one model's stated reasoning without changing its underlying answers.
- **Scoring:** presence/absence scored against dataset labels (sensitivity/specificity above); subtype accuracy assessed qualitatively due to several multi-subtype and partial-match cases.

## Repository contents

| File | Description |
|---|---|
| `rsna_step1_data_loading.py` | Load and inspect the dataset's hemorrhage diagnosis labels |
| `rsna_step2_link_images.py` | Link CSV labels to image files, verify counts |
| `rsna_step2b_qc_check.py` | QC pass — sample hemorrhage-labeled slices across patients |
| `rsna_step3_build_eval_set.py` | Build the balanced 17-image evaluation subset |
| `rsna_step4_export_images.py` | Export eval images as a downloadable zip |
| `rsna_step5_linkedin_grid.py` | Generate the labeled 17-panel summary grid |
| `eval_tracker.xlsx` | Full per-case tracking spreadsheet: every model's answer, reviewer notes, and scoring |
| `ICH_AI_Eval_Writeup.docx` | Full narrative writeup — methods, results, discussion, limitations |
| `linkedin_grid.png` | Labeled grid of all 17 evaluation images |

## Limitations

- **Single-slice evaluation.** In at least two cases, all four models and the reviewer agreed no hemorrhage was visible on the specific slice shown, despite a patient-level positive label — most likely because the true finding is visible on a different slice for that patient.
- **No image orientation markers** on the source JPEGs, so laterality judgments (including the reviewer's own) rely on assumed convention rather than confirmed metadata.
- **Small sample.** 17 cases characterizes qualitative failure patterns but is too small for precise performance estimates.
- **Consumer chat interfaces, not APIs** — answers may reflect product-level behavior not present via direct API access.
- **Reviewer scope.** The reviewer holds physician credentials in anatomic pathology and neuropathology, not neuroradiology, and did not overrule the dataset's published radiologist-panel labels at any point. Reviewer notes explain visual plausibility and flag evaluation limitations; they are not an independent diagnostic adjudication.

## Citation

Hssayeni, M. (2020), "Computed Tomography Images for Intracranial Hemorrhage Detection and Segmentation", Mendeley Data, V1. Published via PhysioNet.
