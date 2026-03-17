# pages-to-docx

Batch convert Apple Pages files (`.pages`) to Word (`.docx`) format using LibreOffice.

## Prerequisites

- **Python 3.6+**
- **LibreOffice** — [download here](https://www.libreoffice.org/download/)

## Usage

1. Drop your `.pages` files into the `input/` folder.
2. Run the script:
   ```
   python convert_pages.py
   ```
3. Converted `.docx` files appear in the `output/` folder.
4. Successfully converted originals are automatically deleted from `input/`.

## How it works

The script calls LibreOffice in headless mode to perform the conversion. It auto-detects LibreOffice from your system PATH or common Windows install locations.

## License

MIT
