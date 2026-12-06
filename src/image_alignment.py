
import cv2
import numpy as np

from data_loader import load_dataset, BASE_DIR
from mask_processor import decode_mask


OUTPUT_DIR = BASE_DIR / "outputs"


def align_images(cad, real, mask):
    """
    Initial alignment using image dimensions.
    Assumes approximately matching camera viewpoints.
    """

    height, width = real.shape[:2]

    aligned_cad = cv2.resize(
        cad,
        (width, height),
        interpolation=cv2.INTER_LINEAR
    )

    stencil = decode_mask(mask)

    aligned_mask = cv2.resize(
        stencil,
        (width, height),
        interpolation=cv2.INTER_NEAREST
    )

    return aligned_cad, aligned_mask


def create_alignment_preview(real, mask, parts):

    preview = real.copy()

    thickness = max(
        2, real.shape[1] // 700
    )

    for part in parts:

        part_id = int(part["StencilValue"])

        binary = (
            mask == part_id
        ).astype(np.uint8)

        if cv2.countNonZero(binary) == 0:
            continue

        contours, _ = cv2.findContours(
            binary,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        cv2.drawContours(
            preview,
            contours,
            -1,
            (0, 255, 255),
            thickness
        )

    return preview


def process_sample(sample_name):

    print("\n" + "=" * 55)
    print("ALIGNING:", sample_name)
    print("=" * 55)

    data = load_dataset(sample_name)

    cad = data["cad_image"]
    real = data["real_image"]
    mask = data["mask_image"]
    parts = data["parts"]

    print("Original CAD shape:", cad.shape)
    print("Original Real shape:", real.shape)
    print("Original Mask shape:", mask.shape)

    aligned_cad, aligned_mask = align_images(
        cad, real, mask
    )

    preview = create_alignment_preview(
        real,
        aligned_mask,
        parts
    )

    sample_output = OUTPUT_DIR / sample_name
    sample_output.mkdir(
        parents=True, exist_ok=True
    )

    cv2.imwrite(
        str(sample_output / "aligned_cad.png"),
        cv2.cvtColor(
            aligned_cad,
            cv2.COLOR_RGB2BGR
        )
    )

    cv2.imwrite(
        str(sample_output / "aligned_mask.png"),
        aligned_mask
    )

    cv2.imwrite(
        str(sample_output / "alignment_preview.png"),
        cv2.cvtColor(
            preview,
            cv2.COLOR_RGB2BGR
        )
    )

    print("Aligned CAD shape:", aligned_cad.shape)
    print("Aligned Mask shape:", aligned_mask.shape)

    print("Initial alignment completed!")
    print("Output saved to:", sample_output)

    return aligned_cad, aligned_mask


if __name__ == "__main__":

    print("VISIONINSPECT AI")
    print("CAD AND REAL IMAGE ALIGNMENT")

    process_sample("sample_01")
    process_sample("sample_02")

    print("\n" + "=" * 55)
    print("INITIAL ALIGNMENT COMPLETED SUCCESSFULLY")
    print("=" * 55)
