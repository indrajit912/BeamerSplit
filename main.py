"""
BeamerSplit: Convert Beamer PDF slides into individual images suitable for import into Keynote on iPad.

Author: Indrajit Ghosh
Created On: Aug 06, 2025

This script converts each slide of a Beamer PDF file into separate image files (PNG or JPEG),
and stores them in a timestamped directory inside the given output directory.

The generated images are named 1.png, 2.png, ..., and so on, and can be easily imported
into presentation software like Keynote on iPad using an SSD or cloud storage.

Usage:
    python main.py -f path/to/slides.pdf -o /path/to/output/dir --dpi 300 --format png

Example:
    python main.py -f my_talk.pdf -o ~/Desktop/

This will create something like:
    ~/Desktop/keynote_06_08_25_06_37_PM/
        ├── 1.png
        ├── 2.png
        └── ...
"""

import os
from pdf2image import convert_from_path
import argparse
from datetime import datetime

def pdf_to_images(pdf_path, base_output_dir, dpi=300, image_format="png"):
    """
    Convert a Beamer PDF file to slide images.

    Args:
        pdf_path (str): Path to the input PDF file.
        base_output_dir (str): Base directory where the output folder will be created.
        dpi (int): Resolution (dots per inch) for output images. Default is 300.
        image_format (str): Output image format - "png" or "jpeg". Default is "png".

    Raises:
        FileNotFoundError: If the PDF file does not exist.
    """
    if not os.path.isfile(pdf_path):
        raise FileNotFoundError(f"PDF file '{pdf_path}' not found.")

    # Create a timestamped output subdirectory
    timestamp = datetime.now().strftime("%d_%m_%y_%I_%M_%p")
    output_dir = os.path.join(base_output_dir, f"keynote_{timestamp}")
    os.makedirs(output_dir, exist_ok=True)

    print(f"Converting PDF: {pdf_path}")
    print(f"Saving slides to: {output_dir}")

    # Convert PDF to images
    images = convert_from_path(pdf_path, dpi=dpi)

    for i, image in enumerate(images, start=1):
        slide_name = f"{i}.{image_format}"
        image_path = os.path.join(output_dir, slide_name)
        image.save(image_path, image_format.upper())
        print(f"Saved {image_path}")

    print(f"\n✅ Done! {len(images)} slides exported to '{output_dir}'.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert Beamer PDF to slide images for Keynote on iPad.")
    parser.add_argument("-f", "--filepath", required=True, help="Path to the Beamer PDF file")
    parser.add_argument("-o", "--output-dir", required=True, help="Base directory to create output folder in")
    parser.add_argument("--dpi", type=int, default=300, help="Image DPI (default: 300)")
    parser.add_argument("--format", default="png", choices=["png", "jpeg"], help="Image format (default: png)")

    args = parser.parse_args()
    pdf_to_images(args.filepath, args.output_dir, dpi=args.dpi, image_format=args.format)
