# make-contact-sheet

A command-line tool that generates printable PDF contact sheets from directories of SVG files. Each thumbnail is labeled with its relative file path, making it easy to catalog and reference assets.

## Features

- Recursively scans directories for SVG files
- Generates a multi-page PDF contact sheet with a grid of thumbnails
- Labels each thumbnail with its relative path from the source directory
- Configurable grid columns, paper size, DPI, margins, and optional page title
- Gracefully handles broken SVGs (shows a placeholder without stopping the rest)
- Progress bar for large directories

## Requirements

- Python 3.10+
- System library: `libcairo2` (usually pre-installed on Linux; on macOS install via `brew install cairo`)

## Installation

```bash
git clone https://github.com/your-username/make-contact-sheet.git
cd make-contact-sheet
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

Or install dependencies directly:

```bash
pip install -r requirements.txt
```

## Usage

```bash
make-contact-sheet DIRECTORY [OPTIONS]
```

### Arguments

| Argument    | Description                        |
|-------------|------------------------------------|
| `DIRECTORY` | Path to the directory to scan      |

### Options

| Option                | Default   | Description                              |
|-----------------------|-----------|------------------------------------------|
| `-o, --output FILE`   | `<DIRECTORY>/contact-sheet.pdf` | Output PDF path |
| `-c, --columns N`     | `4`       | Number of columns in the grid (1-12)     |
| `--paper-size`        | `letter`  | Paper size: `letter` or `a4`             |
| `--dpi N`             | `150`     | Rendering DPI for SVG thumbnails (72-600)|
| `--title TEXT`        |           | Title printed at the top of each page    |
| `--margin MM`         | `12.7`    | Page margin in millimeters               |
| `-v, --verbose`       |           | Enable verbose logging                   |
| `--help`              |           | Show help and exit                       |

### Examples

Basic usage — scans a directory and outputs a PDF next to it:

```bash
make-contact-sheet ./my-svgs/
```

Custom output path with 6-column layout:

```bash
make-contact-sheet ./my-svgs/ -o catalog.pdf -c 6
```

A4 paper with a title and high-DPI rendering:

```bash
make-contact-sheet ./svg-library/ -o catalog.pdf --paper-size a4 --title "SVG Asset Library" --dpi 300
```

Verbose mode to diagnose render failures:

```bash
make-contact-sheet ./my-svgs/ -v
```

## Output

The generated PDF contains a grid of square thumbnails, one per SVG file, with the relative file path printed beneath each. Files are sorted alphabetically by path. The default layout fits 16 thumbnails per page (4 columns x 4 rows) on US Letter paper.

Files that fail to render are shown as gray placeholders with a "render failed" label — the rest of the contact sheet is still generated normally.

## Project Structure

```
make-contact-sheet/
├── pyproject.toml                        # Project metadata and dependencies
├── requirements.txt                      # Pip dependencies
├── make_contact_sheet/
│   ├── __init__.py                       # Package version
│   ├── cli.py                            # Click CLI entry point
│   ├── scanner.py                        # Recursive file discovery
│   ├── renderer.py                       # SVG to PNG rendering (CairoSVG)
│   ├── layout.py                         # Grid math and pagination
│   ├── composer.py                       # PDF assembly (fpdf2)
│   └── models.py                         # Data classes and configuration
```

## License

MIT
