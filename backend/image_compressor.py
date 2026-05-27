from PIL import Image
import os


def compress_image(input_path, output_path, quality):
    """
    Compress an image by reducing its quality.
    """

    # ---------- Validation ----------
    if not os.path.exists(input_path):
        raise FileNotFoundError("Input image not found")

    if not (10 <= quality <= 90):
        raise ValueError("Quality must be between 10 and 90")

    # ---------- File Size Before ----------
    original_size = os.path.getsize(input_path)

    # ---------- Open Image Safely ----------
    with Image.open(input_path) as image:

        # -------- JPEG --------
        if output_path.lower().endswith((".jpg", ".jpeg")):

            # Convert ANY non-RGB to RGB
            if image.mode != "RGB":
                image = image.convert("RGB")

            image.save(
                output_path,
                format="JPEG",
                quality=quality
            )

        # -------- PNG --------
        elif output_path.lower().endswith(".png"):

            compress_level = max(0, min(9, (100 - quality) // 10))

            image.save(
                output_path,
                format="PNG",
                compress_level=compress_level
            )

        # -------- Other Formats --------
        else:
            image.save(output_path)

    # ---------- File Size After ----------
    compressed_size = os.path.getsize(output_path)

    return original_size, compressed_size