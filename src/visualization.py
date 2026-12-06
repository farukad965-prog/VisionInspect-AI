
from pathlib import Path
import cv2
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"
OUTPUT_DIR = BASE_DIR / "outputs"

# OpenCV uses BGR color format
COLORS = {
    "PRESENT": (0, 255, 0),
    "MISSING": (0, 0, 255),
    "UNVERIFIABLE": (0, 255, 255)
}


def visualize_inspection(sample_name, image_name):

    sample_dir = DATASET_DIR / sample_name
    output_dir = OUTPUT_DIR / sample_name

    filename = Path(image_name).stem

    image = cv2.imread(
        str(sample_dir / image_name)
    )

    if image is None:
        raise FileNotFoundError(
            f"Image not found: {image_name}"
        )

    regions = pd.read_csv(
        output_dir / "component_regions.csv"
    )

    report = pd.read_csv(
        output_dir / f"{filename}_inspection.csv"
    )

    # Corrected merge operation
    data = regions.drop(
        columns=["Status"],
        errors="ignore"
    ).merge(
        report[["Component ID", "Status"]],
        on="Component ID"
    )

    annotated = image.copy()

    height, width = image.shape[:2]

    thickness = max(2, int(width / 700))
    font_scale = max(0.5, width / 2500)

    # Draw component bounding boxes
    for _, row in data.iterrows():

        component_id = int(row["Component ID"])

        x = int(row["X"])
        y = int(row["Y"])
        w = int(row["Width"])
        h = int(row["Height"])

        status = row["Status"]

        # Skip components without usable regions
        if w < 15 or h < 15:
            continue

        if row["Pixel Area"] < 100:
            continue

        color = COLORS.get(
            status, (255, 255, 255)
        )

        cv2.rectangle(
            annotated,
            (x, y),
            (x + w, y + h),
            color,
            thickness
        )

        label = f"ID {component_id}: {status}"

        cv2.putText(
            annotated,
            label,
            (x, max(25, y - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            font_scale,
            color,
            thickness,
            cv2.LINE_AA
        )

    # Count inspection results
    present = int(
        (report["Status"] == "PRESENT").sum()
    )

    missing = int(
        (report["Status"] == "MISSING").sum()
    )

    unverifiable = int(
        (report["Status"] == "UNVERIFIABLE").sum()
    )

    total = len(report)

    # Create inspection summary panel
    panel_height = max(180, int(height * 0.12))

    annotated = cv2.copyMakeBorder(
        annotated,
        panel_height,
        0,
        0,
        0,
        cv2.BORDER_CONSTANT,
        value=(25, 25, 25)
    )

    title_scale = max(0.8, width / 1800)

    cv2.putText(
        annotated,
        "VISIONINSPECT AI",
        (30, int(panel_height * 0.25)),
        cv2.FONT_HERSHEY_SIMPLEX,
        title_scale,
        (255, 255, 255),
        thickness,
        cv2.LINE_AA
    )

    cv2.putText(
        annotated,
        f"{sample_name} | {image_name}",
        (30, int(panel_height * 0.50)),
        cv2.FONT_HERSHEY_SIMPLEX,
        font_scale,
        (220, 220, 220),
        thickness,
        cv2.LINE_AA
    )

    summary_items = [
        (f"Total: {total}", (255, 255, 255)),
        (f"Present: {present}", COLORS["PRESENT"]),
        (f"Missing: {missing}", COLORS["MISSING"]),
        (
            f"Unverifiable: {unverifiable}",
            COLORS["UNVERIFIABLE"]
        )
    ]

    for i, (label, color) in enumerate(summary_items):

        cv2.putText(
            annotated,
            label,
            (
                30 + i * (width // 4),
                int(panel_height * 0.80)
            ),
            cv2.FONT_HERSHEY_SIMPLEX,
            font_scale,
            color,
            thickness,
            cv2.LINE_AA
        )

    # Save annotated inspection image
    output_path = (
        output_dir / f"{filename}_annotated.png"
    )

    saved = cv2.imwrite(
        str(output_path),
        annotated
    )

    if not saved:
        raise IOError(
            f"Unable to save: {output_path}"
        )

    print("\n" + "=" * 55)
    print("DATASET:", sample_name)
    print("IMAGE:", image_name)
    print("Total components:", total)
    print("Present:", present)
    print("Missing:", missing)
    print("Unverifiable:", unverifiable)
    print("Annotated image saved!")
    print("Location:", output_path)


if __name__ == "__main__":

    print("VISIONINSPECT AI")
    print("VISUAL DEFECT HIGHLIGHTING")

    visualize_inspection(
        "sample_01", "BG_00.png"
    )

    visualize_inspection(
        "sample_02", "BG_00.png"
    )

    visualize_inspection(
        "sample_02", "BG_00_TestImage.png"
    )

    visualize_inspection(
        "sample_02", "BG_00_TestImage2.png"
    )

    visualize_inspection(
        "sample_02", "BG_00_TestImage3.png"
    )

    print("\n" + "=" * 55)
    print("ALL VISUALIZATIONS COMPLETED SUCCESSFULLY")
    print("=" * 55)
