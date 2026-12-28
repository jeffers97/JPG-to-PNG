# JPG to PNG

A small command-line tool that converts every JPG in a folder to PNG.

- Keeps photos the right way up by applying their EXIF rotation
- Handles CMYK JPGs, which PNG can't store directly
- Skips PNGs that already exist unless you say otherwise
- Leaves your original JPGs untouched

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Usage

```bash
# Save the PNGs next to the JPGs
python3 jpg_to_png.py photos

# Save them to another folder
python3 jpg_to_png.py photos converted

# Replace PNGs that already exist
python3 jpg_to_png.py photos converted --overwrite
```

## Tests

```bash
python3 -m pip install pytest
python3 -m pytest
```
