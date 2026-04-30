# CN7023 - Artificial Intelligence & Machine Vision (Week-03 Tutorial)

## Student Details
- Name: Arthiga Karthigesu
- Student ID: 3025481
- Practical Tutor / Group: Dr Azhar Mahmood, Group 19
- Date: 18/02/2026

## 1) Topic of Coursework Project
**Title:** Potato Leaf Disease Classification (Early Blight vs Late Blight vs Healthy)

**Short description (solution + challenges):**
I am designing an image classification solution that detects potato leaf conditions from images and classifies them into **Early Blight**, **Late Blight**, or **Healthy**. This supports early disease detection in agriculture and helps reduce crop loss.

**Main challenges:**
- Leaf images vary due to lighting, camera angle, distance, and background noise (real-world conditions).
- Disease symptoms can appear visually similar, so the model must learn fine-grained patterns.
- Strong preprocessing and augmentation are needed to improve generalization.

## 2) Dataset Details

| Field | Value |
|---|---|
| Dataset Name | PlantVillage (Potato subset: Early Blight, Late Blight, Healthy) |
| Dataset Link (URL) | https://www.tensorflow.org/datasets/catalog/plant_village |
| Dataset Size | TFDS full PlantVillage: 827.82 MiB (potato-only subset is smaller) |
| Image Dimensions (W x H) | Resize to 224x224 or 256x256 (RGB) |
| Number of Classes | 3 (Potato_Early_Blight, Potato_Late_Blight, Potato_Healthy) |
| Number of Images per Class | Early Blight: 1000, Late Blight: 1000, Healthy: 1000 |
| Notes | Normalize pixels to 0-1. Use augmentation: flip, rotate, zoom, brightness/contrast. |

## 3) Top 3 Methods from Literature (Google Scholar)

### Method 1: Transfer Learning with EfficientNet / ResNet
Use pretrained CNNs (ImageNet weights) and fine-tune for potato leaf classes. This is a strong baseline due to robust feature extraction.
- Paper link: https://www.sciencedirect.com/science/article/abs/pii/S1574954120301321
- Google Scholar: https://scholar.google.com/scholar?q=Plant+leaf+disease+classification+EfficientNet

### Method 2: Multi-Level Deep Learning for Potato Leaf Disease Recognition
Use multi-stage processing (for example, improved preprocessing or leaf/symptom emphasis) before deep learning classification to improve robustness under noisy backgrounds.
- Paper link: https://www.mdpi.com/2079-9292/10/17/2064
- Google Scholar: https://scholar.google.com/scholar?q=Multi+Level+Deep+Learning+Model+Potato+Leaf+Disease

### Method 3: Hybrid CNN + Vision Transformer (CNN-ViT)
Combine CNN (local texture detail) with ViT (global attention context). This can better capture both lesion-level and whole-leaf disease cues.
- Paper link: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0321753
- Google Scholar: https://scholar.google.com/scholar?q=CNN+Vision+Transformer+plant+disease+classification

## 4) Submission Note
- Discuss this document with the tutor and get approval.
- Upload the approved document to the Week-03 Consolidate link.

## References (APA-style with links)
1. TensorFlow Datasets. (n.d.). *PlantVillage dataset (plant_village).* https://www.tensorflow.org/datasets/catalog/plant_village
2. Khan, A., et al. (2022). *Classification of potato leaf diseases using deep learning.* https://pmc.ncbi.nlm.nih.gov/articles/PMC9547307/
3. Too, E. C., et al. (2019/2020). *Leaf disease classification using deep learning / transfer learning.* https://www.sciencedirect.com/science/article/abs/pii/S1574954120301321
4. Electronics (MDPI). (2021). *Multi-Level Deep Learning Model for Potato Leaf Disease Recognition.* https://www.mdpi.com/2079-9292/10/17/2064
5. PLOS ONE. (2025). *Dual-branch CNN + Vision Transformer model for crop/leaf disease classification.* https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0321753

## Optional: Evidence from this Workspace
- Model validation report: `report.md`
- Plain text metrics: `report.txt`
- Confusion matrix image: `confusion_matrix.png`
