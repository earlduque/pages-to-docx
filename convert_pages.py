"""
Convert .pages files to .docx (Word) format.

Usage:
    1. Place .pages files in the 'input' folder.
    2. Run: python convert_pages.py
    3. Converted .docx files appear in the 'output' folder.
    4. Original .pages files are deleted after successful conversion.

Requires LibreOffice installed. Download from: https://www.libreoffice.org/download/
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent.resolve()
INPUT_DIR = SCRIPT_DIR / "input"
OUTPUT_DIR = SCRIPT_DIR / "output"

# Common LibreOffice install locations on Windows
SOFFICE_PATHS = [
    r"C:\Program Files\LibreOffice\program\soffice.exe",
    r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
]


def find_soffice():
    """Find the LibreOffice soffice executable."""
    # Check if it's on PATH
    soffice = shutil.which("soffice")
    if soffice:
        return soffice

    # Check common install locations
    for path in SOFFICE_PATHS:
        if os.path.isfile(path):
            return path

    return None


def convert_pages_to_docx(pages_file: Path, output_dir: Path, soffice: str) -> bool:
    """Convert a single .pages file to .docx using LibreOffice."""
    print(f"  Converting: {pages_file.name}")

    try:
        result = subprocess.run(
            [
                soffice,
                "--headless",
                "--convert-to", "docx",
                "--outdir", str(output_dir),
                str(pages_file),
            ],
            capture_output=True,
            text=True,
            timeout=120,
        )

        if result.returncode != 0:
            print(f"  ERROR: LibreOffice failed for {pages_file.name}")
            if result.stderr:
                print(f"  stderr: {result.stderr.strip()}")
            return False

        # Verify the output file was created
        expected_output = output_dir / (pages_file.stem + ".docx")
        if expected_output.exists():
            print(f"  Success: {expected_output.name}")
            return True
        else:
            print(f"  ERROR: Output file not found for {pages_file.name}")
            return False

    except subprocess.TimeoutExpired:
        print(f"  ERROR: Conversion timed out for {pages_file.name}")
        return False
    except Exception as e:
        print(f"  ERROR: {e}")
        return False


def main():
    # Create folders if they don't exist
    INPUT_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

    # Find LibreOffice
    soffice = find_soffice()
    if not soffice:
        print("ERROR: LibreOffice not found.")
        print("Install it from: https://www.libreoffice.org/download/")
        print("Then re-run this script.")
        sys.exit(1)

    print(f"Using LibreOffice: {soffice}")

    # Find all .pages files in input folder
    pages_files = list(INPUT_DIR.glob("*.pages"))

    if not pages_files:
        print(f"No .pages files found in: {INPUT_DIR}")
        print("Place your .pages files there and run again.")
        return

    print(f"Found {len(pages_files)} .pages file(s)\n")

    success_count = 0
    fail_count = 0

    for pages_file in pages_files:
        if convert_pages_to_docx(pages_file, OUTPUT_DIR, soffice):
            # Delete the original after successful conversion
            pages_file.unlink()
            print(f"  Deleted original: {pages_file.name}\n")
            success_count += 1
        else:
            print(f"  Kept original (conversion failed): {pages_file.name}\n")
            fail_count += 1

    print(f"Done: {success_count} converted, {fail_count} failed")


if __name__ == "__main__":
    main()
