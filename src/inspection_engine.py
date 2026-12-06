
from pathlib import Path
import cv2
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"
OUTPUT_DIR = BASE_DIR / "outputs"


def preprocess(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    gray = cv2.GaussianBlur(gray, (5, 5), 0)

    return gray


def inspect_image(sample_name, image_name):

    sample_dir = DATASET_DIR / sample_name
    output_dir = OUTPUT_DIR / sample_name

    image = cv2.imread(str(sample_dir / image_name))

    mask = cv2.imread(
        str(output_dir / "aligned_mask.png"),
        cv2.IMREAD_GRAYSCALE
    )

    if image is None or mask is None:
        raise FileNotFoundError("Image or mask not found")

    if image.shape[:2] != mask.shape:
        raise ValueError("Image and mask dimensions differ")

    regions = pd.read_csv(
        output_dir / "component_regions.csv"
    )

    gray = preprocess(image)

    edges = cv2.Canny(gray, 40, 120)

    distance = cv2.distanceTransform(
        255 - edges, cv2.DIST_L2, 5
    )

    reference = None

    if sample_name == "sample_02":

        reference_image = cv2.imread(
            str(sample_dir / "BG_00.png")
        )

        if reference_image is not None:
            if reference_image.shape == image.shape:
                reference = preprocess(reference_image)

    results = []

    for _, row in regions.iterrows():

        component_id = int(row["Component ID"])
        component_name = row["Component Name"]

        x = int(row["X"])
        y = int(row["Y"])
        w = int(row["Width"])
        h = int(row["Height"])

        status = "UNVERIFIABLE"
        edge_score = 0.0
        change_score = 0.0

        if w >= 15 and h >= 15 and row["Pixel Area"] >= 100:

            region = (
                mask[y:y+h, x:x+w] == component_id
            ).astype(np.uint8)

            boundary = cv2.morphologyEx(
                region,
                cv2.MORPH_GRADIENT,
                np.ones((3, 3), np.uint8)
            )

            local_distance = distance[y:y+h, x:x+w]

            tolerance = min(25, max(5, min(w, h) * 0.12))

            boundary_pixels = boundary > 0

            if np.any(boundary_pixels) and np.any(region):

                edge_score = float(np.mean(
                    local_distance[boundary_pixels]
                    <= tolerance
                ))

                if reference is not None:

                    difference = cv2.absdiff(
                        gray[y:y+h, x:x+w],
                        reference[y:y+h, x:x+w]
                    )

                    change_score = float(np.mean(
                        difference[region > 0]
                    )) / 255.0

                    if change_score < 0.025 and edge_score >= 0.65:
                        status = "PRESENT"

                    elif change_score >= 0.08 and edge_score < 0.35:
                        status = "MISSING"

                    else:
                        status = "UNVERIFIABLE"

                else:

                    if edge_score >= 0.65:
                        status = "PRESENT"

                    else:
                        status = "UNVERIFIABLE"

        results.append({
            "Component ID": component_id,
            "Component Name": component_name,
            "Edge Score": round(edge_score, 4),
            "Change Score": round(change_score, 4),
            "Status": status
        })

    report = pd.DataFrame(results)

    filename = Path(image_name).stem

    report.to_csv(
        output_dir / f"{filename}_inspection.csv",
        index=False
    )

    print("\n" + "=" * 55)
    print("DATASET:", sample_name)
    print("IMAGE:", image_name)
    print("=" * 55)

    print(report["Status"].value_counts())

    print("\nMissing components:")

    missing = report[report["Status"] == "MISSING"]

    if missing.empty:
        print("No components classified as missing")
    else:
        print(missing[["Component ID", "Component Name"]])

    print("\nInspection report saved!")

    return report


if __name__ == "__main__":

    print("VISIONINSPECT AI")
    print("INTELLIGENT COMPONENT INSPECTION")

    inspect_image("sample_01", "BG_00.png")

    inspect_image("sample_02", "BG_00.png")

    inspect_image("sample_02", "BG_00_TestImage.png")

    inspect_image("sample_02", "BG_00_TestImage2.png")

    inspect_image("sample_02", "BG_00_TestImage3.png")

    print("\nALL INSPECTIONS COMPLETED SUCCESSFULLY")
