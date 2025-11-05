#!/home/keyofsing/Projects/AI/venv/bin/python
import os
from PIL import Image
from pathlib import Path

def convert_tif_to_jpg(src_dir, dst_dir="converted"):
    src_dir = Path(src_dir)
    dst_dir = Path(dst_dir)
    dst_dir.mkdir(parents=True, exist_ok=True)

    for file in src_dir.glob("*.tif*"):  # matches .tif and .tiff
        try:
            with Image.open(file) as img:
                # convert to RGB (tif might have alpha/grayscale)
                rgb_img = img.convert("RGB")
                out_path = dst_dir / (file.stem + ".jpg")
                rgb_img.save(out_path, "JPEG", quality=95, optimize=True)
                print(f"Converted: {file.name} -> {out_path.name}")
        except Exception as e:
            print(f"❌ Failed to convert {file.name}: {e}")

if __name__ == "__main__":
    convert_tif_to_jpg("assets/fingerprints")  # change path if needed