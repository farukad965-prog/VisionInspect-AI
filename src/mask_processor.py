
import cv2
import numpy as np
import pandas as pd

from data_loader import load_dataset, BASE_DIR


OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


def decode_mask(mask_image):
    """Extract component IDs from the red channel."""

    red = mask_image[:, :, 0]
    green = mask_image[:, :, 1]
    blue = mask_image[:, :, 2]

    if np.any(green != 0) or np.any(blue != 0):
        raise ValueError(
            "Unexpected mask encoding. Check channels."
        )

    return red


def extract_components(mask_image, parts):
    """Extract component locations and pixel areas."""

    stencil = decode_mask(mask_image)
    components = []

    for part in parts:

        part_id = int(part["StencilValue"])
        part_name = part["Name"]

        binary_mask = (
            stencil == part_id
        ).astype(np.uint8)

        area = cv2.countNonZero(binary_mask)

        component = {
            "id": part_id,
            "name": part_name,
            "area": area,
            "visible": area > 0,
            "bbox": None,
            "center": None
        }

        if area > 0:

            x, y, w, h = cv2.boundingRect(
                binary_mask
            )

            moments = cv2.moments(binary_mask)

            cx = int(
                moments["m10"] / moments["m00"]
            )

            cy = int(
                moments["m01"] / moments["m00"]
            )

            component["bbox"] = (x, y, w, h)
            component["center"] = (cx, cy)

        components.append(component)

    return components


def create_visualization(mask_image, parts):
    """Create a color-coded component mask."""

    stencil = decode_mask(mask_image)

    height, width = stencil.shape

    colored_mask = np.zeros(
        (height, width, 3),
        dtype=np.uint8
    )

    rng = np.random.default_rng(42)

    for part in parts:

        part_id = int(part["StencilValue"])

        color = rng.integers(
            70, 256, size=3
        ).astype(np.uint8)

        colored_mask[stencil == part_id] = color

    return colored_mask


def process_sample(sample_name):

    print("\n" + "=" * 55)
    print("PROCESSING:", sample_name)
    print("=" * 55)

    data = load_dataset(sample_name)

    stencil = decode_mask(data["mask_image"])

    registered_ids = {
        int(p["StencilValue"])
        for p in data["parts"]
    }

    mask_ids = set(np.unique(stencil).tolist())
    mask_ids.discard(0)

    unknown_ids = mask_ids - registered_ids

    if unknown_ids:
        raise ValueError(
            f"Unknown mask IDs: {unknown_ids}"
        )

    components = extract_components(
        data["mask_image"],
        data["parts"]
    )

    colored_mask = create_visualization(
        data["mask_image"],
        data["parts"]
    )

    cad = data["cad_image"].copy()

    if cad.shape[:2] != stencil.shape:
        raise ValueError(
            "CAD and mask dimensions do not match"
        )

    overlay = cad.copy()
    foreground = stencil != 0

    blended = cv2.addWeighted(
        cad, 0.55,
        colored_mask, 0.45,
        0
    )

    overlay[foreground] = blended[foreground]

    visible_count = 0
    report = []

    for component in components:

        if component["visible"]:

            visible_count += 1
            status = "Visible in CAD"

            x, y, w, h = component["bbox"]

            cv2.rectangle(
                overlay,
                (x, y),
                (x + w - 1, y + h - 1),
                (0, 255, 0),
                2
            )

            cv2.putText(
                overlay,
                str(component["id"]),
                (x, max(20, y - 5)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )

        else:
            status = "Not visible in CAD"

        report.append({
            "Component ID": component["id"],
            "Component Name": component["name"],
            "Pixel Area": component["area"],
            "CAD Visibility": status
        })

        print(
            f"ID: {component['id']:2} | "
            f"{component['name']} | {status}"
        )

    sample_output = OUTPUT_DIR / sample_name
    sample_output.mkdir(exist_ok=True)

    cv2.imwrite(
        str(sample_output / "colored_mask.png"),
        cv2.cvtColor(
            colored_mask,
            cv2.COLOR_RGB2BGR
        )
    )

    cv2.imwrite(
        str(sample_output / "cad_components.png"),
        cv2.cvtColor(
            overlay,
            cv2.COLOR_RGB2BGR
        )
    )

    df = pd.DataFrame(report)

    df.to_csv(
        sample_output / "component_report.csv",
        index=False
    )

    print("\nINSPECTION SUMMARY")
    print("Total registered:", len(components))
    print("Visible in CAD:", visible_count)
    print(
        "Not visible in CAD:",
        len(components) - visible_count
    )

    print("\nOutput saved to:", sample_output)

    return components


if __name__ == "__main__":

    print("VISIONINSPECT AI")
    print("Mask Processing and Component Extraction")

    process_sample("sample_01")
    process_sample("sample_02")

    print("\n" + "=" * 55)
    print("MASK PROCESSING COMPLETED SUCCESSFULLY")
    print("=" * 55)
