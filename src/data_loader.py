
import json
from pathlib import Path

import numpy as np
from PIL import Image


# Main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset directory
DATASET_DIR = BASE_DIR / "dataset"


def load_image(image_path):
    """Load an image as an RGB NumPy array."""

    if not image_path.exists():
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    with Image.open(image_path) as image:
        return np.array(image.convert("RGB"))


def load_json(json_path):
    """Load component names and stencil values."""

    if not json_path.exists():
        raise FileNotFoundError(
            f"JSON not found: {json_path}"
        )

    with open(json_path, "r", encoding="utf-8-sig") as file:
        data = json.load(file)

    # Both datasets use a dictionary containing a list
    # of component mappings.
    if not isinstance(data, dict) or len(data) != 1:
        raise ValueError("Unexpected JSON structure")

    parts = next(iter(data.values()))

    if not isinstance(parts, list):
        raise ValueError("Component list is invalid")

    for part in parts:
        if "Name" not in part or "StencilValue" not in part:
            raise ValueError("Invalid component entry")

    return parts


def load_dataset(sample_name):
    """Load all files belonging to one dataset."""

    sample_dir = DATASET_DIR / sample_name

    cad_image = load_image(
        sample_dir / "FG_00.png"
    )

    real_image = load_image(
        sample_dir / "BG_00.png"
    )

    mask_image = load_image(
        sample_dir / "Mask_00_00.bmp"
    )

    parts = load_json(
        sample_dir / "0000.json"
    )

    test_images = sorted(
        sample_dir.glob("BG_00_TestImage*.png")
    )

    return {
        "sample_name": sample_name,
        "cad_image": cad_image,
        "real_image": real_image,
        "mask_image": mask_image,
        "parts": parts,
        "test_images": test_images
    }


def validate_dataset(sample_name):
    """Validate and display dataset information."""

    print("\n" + "=" * 55)
    print(f"DATASET: {sample_name}")
    print("=" * 55)

    data = load_dataset(sample_name)

    print("CAD image loaded successfully")
    print("Real image loaded successfully")
    print("Mask image loaded successfully")
    print("JSON file loaded successfully")

    print("\nImage information:")
    print("CAD shape:", data["cad_image"].shape)
    print("Real shape:", data["real_image"].shape)
    print("Mask shape:", data["mask_image"].shape)

    print("\nTotal registered components:",
          len(data["parts"]))

    print("Total test images:",
          len(data["test_images"]))

    # Verify that every test image can be opened
    for path in data["test_images"]:
        load_image(path)
        print("Test image loaded:", path.name)

    print("\nComponent mapping:")

    for part in data["parts"]:
        print(
            f"ID: {part['StencilValue']:2} | "
            f"Name: {part['Name']}"
        )

    print("\nMask channel values:")

    for index, channel in enumerate(["Red", "Green", "Blue"]):
        values = np.unique(data["mask_image"][:, :, index])
        print(f"{channel}: {values.tolist()[:40]}")

    print("\nDataset validation completed!")

    return data


if __name__ == "__main__":

    print("VISIONINSPECT AI")
    print("Dataset Loading and Validation")

    validate_dataset("sample_01")
    validate_dataset("sample_02")

    print("\n" + "=" * 55)
    print("ALL DATASETS LOADED SUCCESSFULLY")
    print("=" * 55)
