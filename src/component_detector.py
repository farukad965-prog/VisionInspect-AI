
from pathlib import Path
import cv2
import numpy as np
import pandas as pd

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"
OUTPUT_DIR = BASE_DIR / "outputs"


def extract_components(sample_name):

    sample_dir = DATASET_DIR / sample_name
    output_dir = OUTPUT_DIR / sample_name

    # Load real image
    real_image = cv2.imread(
        str(sample_dir / "BG_00.png")
    )

    # Load aligned component mask
    mask = cv2.imread(
        str(output_dir / "aligned_mask.png"),
        cv2.IMREAD_UNCHANGED
    )

    if real_image is None or mask is None:
        raise FileNotFoundError(
            f"Image or mask missing: {sample_name}"
        )

    if mask.ndim != 2:
        raise ValueError("Expected a single-channel ID mask")

    if mask.shape != real_image.shape[:2]:
        raise ValueError("Image and mask dimensions differ")

    # Read component information
    report = pd.read_csv(
        output_dir / "component_report.csv"
    )

    results = []

    for _, row in report.iterrows():

        component_id = int(row["Component ID"])
        component_name = row["Component Name"]

        region = (mask == component_id).astype(np.uint8)
        area = int(np.count_nonzero(region))

        if area == 0:
            status = "UNVERIFIABLE"
            x, y, w, h = 0, 0, 0, 0

        else:
            x, y, w, h = cv2.boundingRect(region)

            if area < 100:
                status = "UNVERIFIABLE"
            else:
                status = "READY FOR INSPECTION"

        results.append({
            "Component ID": component_id,
            "Component Name": component_name,
            "Pixel Area": area,
            "X": x,
            "Y": y,
            "Width": w,
            "Height": h,
            "Status": status
        })

    result_df = pd.DataFrame(results)

    result_df.to_csv(
        output_dir / "component_regions.csv",
        index=False
    )

    print("\nDATASET:", sample_name)
    print("Mask IDs:", np.unique(mask))
    print("Total components:", len(result_df))
    print(result_df["Status"].value_counts())
    print("Component regions saved successfully!")


if __name__ == "__main__":

    print("VISIONINSPECT AI")
    print("COMPONENT REGION EXTRACTION")

    extract_components("sample_01")
    extract_components("sample_02")

    print("\nREGION EXTRACTION COMPLETED SUCCESSFULLY")
