# Potato Disease Classification - Validation Report

**Data dir:** `/kaggle/input/datasets/vithushanan/potato/potato`  
**Model:** `/kaggle/working/potato_model.keras`  
**Image size:** 224×224  
**Batch:** 32  
**Seed:** 42

## Class Order
- Potato___Early_blight
- Potato___Late_blight
- Potato___healthy

## Confusion Matrix
```
[[176   6   0]
 [  1 204   3]
 [  0   7  33]]
```

## Classification Report
```
                       precision    recall  f1-score   support

Potato___Early_blight       0.99      0.97      0.98       182
 Potato___Late_blight       0.94      0.98      0.96       208
     Potato___healthy       0.92      0.82      0.87        40

             accuracy                           0.96       430
            macro avg       0.95      0.92      0.94       430
         weighted avg       0.96      0.96      0.96       430

```
