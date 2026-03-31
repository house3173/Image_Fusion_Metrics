import os
import pandas as pd
from eval_one_image import evaluation_one

# =========================
# Config
# =========================
dataset = "MRI_PET"

image_src1_folder_path = ".//test_image//MRI"
image_src2_folder_path = ".//test_image//Y"

root_folder = ".//test_image//Methods"
save_root_folder = ".//results_metric"

methods = ["SwinFusion"]

valid_exts = (".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff")

# =========================
# Process
# =========================
for method in methods:

    print("==" * 50)
    print(f"===== Processing method: {method} =====")

    fusion_folder = os.path.join(root_folder, method, "MRI_Y")

    results = []

    # duyệt theo source 1 (MRI)
    for filename in os.listdir(image_src1_folder_path):
        if not filename.lower().endswith(valid_exts):
            continue

        path_src1 = os.path.join(image_src1_folder_path, filename)
        path_src2 = os.path.join(image_src2_folder_path, filename)
        path_fused = os.path.join(fusion_folder, filename)

        # kiểm tra tồn tại
        if not (os.path.exists(path_src2) and os.path.exists(path_fused)):
            print(f"Missing file: {filename}")
            continue

        # =========================
        # Evaluation
        # =========================
        EN, MI, NCIE, SF, AG, SD, MLI, Qabf, Nabf, SSIM, MS_SSIM, CC, SCD, VIF, VIFF, Chen, ChenBlum, MSE, PSNR = \
            evaluation_one(path_src1, path_src2, path_fused)

        results.append({
            "Image": filename,
            "EN": EN,
            "MI": MI,
            "FMI": 0,  # placeholder
            "NCIE": NCIE,
            "SF": SF,
            "AG": AG,
            "SD": SD,
            "MLI": MLI,
            "Qabf": Qabf,
            "Nabf": Nabf,
            "SSIM": SSIM,
            "MS_SSIM": MS_SSIM,
            "CC": CC,
            "SCD": SCD,
            "VIF": VIF,
            "VIFF": VIFF,
            "Chen": Chen,
            "ChenBlum": ChenBlum,
            "MSE": MSE,
            "PSNR": PSNR
        })

        print(f"Processed: {filename}")

    # =========================
    # Tạo DataFrame
    # =========================
    df = pd.DataFrame(results)

    if len(df) == 0:
        print(f"No valid images found for method {method}")
        continue

    # Làm tròn
    df = df.round(12)

    # Calculate Min, Max, Std, Mean
    stats = df.describe().loc[["min", "max", "std", "mean"]]
    stats.insert(0, "Image", ["Min", "Max", "Std", "Mean"])
    df = pd.concat([df, stats], ignore_index=True)

    # =========================
    # Save Excel
    # =========================
    output_excel = os.path.join(save_root_folder, f"metrics_{dataset}_{method}.xlsx")
    df.to_excel(output_excel, index=False)

    print(f"\n✓ Saved metrics to {output_excel}")
    print(df)