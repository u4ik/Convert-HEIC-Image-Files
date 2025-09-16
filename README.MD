# HEIC to JPG/PNG Converter

A simple Python script to **recursively convert HEIC image files** to a more standard format (JPG or PNG) in a folder and its subfolders. Optionally, it can delete the original HEIC files after conversion.

---

## Features

- Recursively converts all `.heic` files in a folder and its subfolders.
- Supports conversion to **JPG** or **PNG**.
- Optionally deletes original `.heic` files after conversion.
- Works on **Windows, macOS, and Linux** using Pillow and pillow-heif.
- Preserves original directory structure.

---

## Requirements

- Python 3.10+
- [Pillow](https://pypi.org/project/Pillow/)
- [pillow-heif](https://pypi.org/project/pillow-heif/)

Install dependencies via pip:

```bash
pip install -r requirements.txt
