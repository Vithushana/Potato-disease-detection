
import argparse
from pathlib import Path
import numpy as np
import tensorflow as tf

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data_dir", type=str, default="/kaggle/input/datasets/vithushanan/potato/potato")
    parser.add_argument("--model_path", type=str, default="/kaggle/working/potato_model.keras")
    parser.add_argument("--class_names_path", type=str, default="/kaggle/working/class_names.txt")
    parser.add_argument("--out_dir", type=str, default="/kaggle/working")
    parser.add_argument("--img", type=int, default=224)
    parser.add_argument("--batch", type=int, default=32)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    # Lazy imports (so script runs even if not installed until needed)
    from sklearn.metrics import confusion_matrix, classification_report
    import matplotlib.pyplot as plt

    data_dir = Path(args.data_dir)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Load class names (saved during training)
    class_names = None
    cn_path = Path(args.class_names_path)
    if cn_path.exists():
        class_names = [x.strip() for x in cn_path.read_text(encoding="utf-8").splitlines() if x.strip()]

    # Load model
    model = tf.keras.models.load_model(args.model_path)

    # Re-create validation split (same as training: validation_split=0.2)
    val_ds = tf.keras.utils.image_dataset_from_directory(
        data_dir,
        validation_split=0.2,
        subset="validation",
        seed=args.seed,
        image_size=(args.img, args.img),
        batch_size=args.batch,
        label_mode="int"
    )

    ds_class_names = val_ds.class_names

    # Check ordering
    warning = ""
    if class_names is None:
        class_names = ds_class_names
        warning = "NOTE: class_names.txt not found. Using directory order from dataset loader.\n"
    else:
        if class_names != ds_class_names:
            warning = (
                "WARNING: class_names.txt order != dataset directory order.\n"
                f"class_names.txt: {class_names}\n"
                f"dataset order  : {ds_class_names}\n"
                "If you trained using class_names.txt order, keep the same during prediction.\n"
            )

    # Predict on val
    y_true, y_pred = [], []
    for x, y in val_ds:
        probs = model.predict(x, verbose=0)
        y_true += y.numpy().tolist()
        y_pred += np.argmax(probs, axis=1).tolist()

    cm = confusion_matrix(y_true, y_pred)
    rep = classification_report(y_true, y_pred, target_names=class_names)

    # Save text report
    txt_path = out_dir / "report.txt"
    txt_path.write_text(
        warning
        + f"DATA_DIR: {data_dir}\nMODEL: {args.model_path}\n"
        + f"IMG: {args.img}  BATCH: {args.batch}  SEED: {args.seed}\n\n"
        + "Confusion Matrix:\n"
        + np.array2string(cm)
        + "\n\nClassification Report:\n"
        + rep
        + "\n",
        encoding="utf-8"
    )

    # Save markdown report
    md_path = out_dir / "report.md"
    md_path.write_text(
        warning
        + f"# Potato Disease Classification - Validation Report\n\n"
        + f"**Data dir:** `{data_dir}`  \n"
        + f"**Model:** `{args.model_path}`  \n"
        + f"**Image size:** {args.img}×{args.img}  \n"
        + f"**Batch:** {args.batch}  \n"
        + f"**Seed:** {args.seed}\n\n"
        + "## Class Order\n"
        + "\n".join([f"- {n}" for n in class_names])
        + "\n\n## Confusion Matrix\n"
        + "```\n" + np.array2string(cm) + "\n```\n\n"
        + "## Classification Report\n"
        + "```\n" + rep + "\n```\n",
        encoding="utf-8"
    )

    # Save confusion matrix image
    plt.figure(figsize=(6, 5))
    plt.imshow(cm)
    plt.title("Confusion Matrix (Validation)")
    plt.xlabel("Predicted")
    plt.ylabel("True")
    plt.xticks(range(len(class_names)), class_names, rotation=45, ha="right")
    plt.yticks(range(len(class_names)), class_names)
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            plt.text(j, i, str(cm[i, j]), ha="center", va="center")
    plt.tight_layout()
    plt.savefig(out_dir / "confusion_matrix.png", dpi=200)
    plt.close()

    print("✅ Saved:")
    print("-", txt_path)
    print("-", md_path)
    print("-", out_dir / "confusion_matrix.png")

if __name__ == "__main__":
    main()
