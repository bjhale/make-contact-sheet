import logging
import sys
from pathlib import Path

import click

from .composer import compose_contact_sheet
from .models import PaperSize, SheetConfig
from .scanner import scan_directory


@click.command()
@click.argument(
    "directory",
    type=click.Path(exists=True, file_okay=False, dir_okay=True, path_type=Path),
)
@click.option(
    "-o",
    "--output",
    type=click.Path(dir_okay=False, path_type=Path),
    default=None,
    help="Output PDF path. Defaults to '<directory>/contact-sheet.pdf'.",
)
@click.option(
    "-c",
    "--columns",
    type=click.IntRange(min=1, max=12),
    default=4,
    show_default=True,
    help="Number of columns in the grid.",
)
@click.option(
    "--paper-size",
    type=click.Choice(["letter", "a4"], case_sensitive=False),
    default="letter",
    show_default=True,
    help="Paper size for the PDF.",
)
@click.option(
    "--dpi",
    type=click.IntRange(min=72, max=600),
    default=150,
    show_default=True,
    help="Rendering DPI for SVG thumbnails.",
)
@click.option("--title", type=str, default=None, help="Title printed at the top of each page.")
@click.option(
    "--margin",
    type=float,
    default=12.7,
    show_default=True,
    help="Page margin in mm.",
)
@click.option("-v", "--verbose", is_flag=True, default=False, help="Enable verbose logging.")
def main(directory, output, columns, paper_size, dpi, title, margin, verbose):
    """Generate a PDF contact sheet from SVG files in DIRECTORY."""
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.WARNING,
        format="%(levelname)s: %(message)s",
    )

    if output is None:
        output = directory / "contact-sheet.pdf"

    paper = PaperSize.LETTER if paper_size == "letter" else PaperSize.A4

    config = SheetConfig(
        columns=columns,
        paper_size=paper,
        margin_mm=margin,
        thumbnail_dpi=dpi,
        title=title,
    )

    click.echo(f"Scanning {directory} for SVG files...")
    entries = scan_directory(directory, extensions={".svg"})

    if not entries:
        click.echo("No SVG files found.", err=True)
        sys.exit(1)

    click.echo(f"Found {len(entries)} SVG file(s).")

    with click.progressbar(length=len(entries), label="Rendering contact sheet") as bar:

        def progress(current, total):
            bar.update(1)

        rendered = compose_contact_sheet(entries, config, output, progress_callback=progress)

    click.echo(f"Done. {rendered}/{len(entries)} images rendered. Output: {output}")

    if rendered < len(entries):
        click.echo(
            f"Warning: {len(entries) - rendered} file(s) failed to render. Use -v for details.",
            err=True,
        )
