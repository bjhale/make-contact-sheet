import logging
from io import BytesIO
from pathlib import Path
from typing import Callable

from fpdf import FPDF

from .layout import compute_cell_size, generate_cell_positions
from .models import ImageEntry, SheetConfig
from .renderer import render_to_png

logger = logging.getLogger(__name__)


def _pixel_size_for_cell(cell_width_mm: float, dpi: int) -> int:
    """Convert mm cell width to pixel render size at given DPI."""
    inches = cell_width_mm / 25.4
    return max(int(inches * dpi), 50)


def compose_contact_sheet(
    entries: list[ImageEntry],
    config: SheetConfig,
    output_path: Path,
    progress_callback: Callable[[int, int], None] | None = None,
) -> int:
    """Build the contact sheet PDF. Returns the number of successfully rendered entries."""
    if not entries:
        logger.warning("No images to process.")
        return 0

    positions = generate_cell_positions(len(entries), config)
    cell_width_mm, _ = compute_cell_size(config)
    render_px = _pixel_size_for_cell(cell_width_mm, config.thumbnail_dpi)

    paper = config.paper_size
    pdf = FPDF(unit="mm", format=(paper.width_mm, paper.height_mm))
    pdf.set_auto_page_break(auto=False)
    pdf.set_margins(0, 0, 0)

    current_page = -1
    rendered_count = 0

    for idx, (entry, (page_num, cell)) in enumerate(zip(entries, positions)):
        if page_num != current_page:
            pdf.add_page()
            current_page = page_num

            if config.title:
                pdf.set_font("Helvetica", "B", 10)
                pdf.set_xy(config.margin_mm, config.margin_mm)
                pdf.cell(
                    w=paper.width_mm - 2 * config.margin_mm,
                    h=8,
                    text=config.title,
                    align="C",
                )

        # Render SVG to PNG
        png_bytes = render_to_png(entry.absolute_path, render_px, render_px)

        if png_bytes is not None:
            img_stream = BytesIO(png_bytes)
            img_stream.name = f"thumb_{idx}.png"
            pdf.image(
                img_stream,
                x=cell.x_mm,
                y=cell.y_mm,
                w=cell.width_mm,
                h=cell.height_mm,
                keep_aspect_ratio=True,
            )
            rendered_count += 1
        else:
            # Placeholder for failed renders
            pdf.set_draw_color(200, 200, 200)
            pdf.set_fill_color(245, 245, 245)
            pdf.rect(cell.x_mm, cell.y_mm, cell.width_mm, cell.height_mm, style="DF")
            pdf.set_font("Helvetica", "", 6)
            pdf.set_text_color(180, 0, 0)
            pdf.set_xy(cell.x_mm, cell.y_mm + cell.height_mm / 2 - 3)
            pdf.cell(cell.width_mm, 6, text="render failed", align="C")
            pdf.set_text_color(0, 0, 0)

        # Label with relative path
        pdf.set_font("Helvetica", "", config.label_font_size)
        pdf.set_text_color(60, 60, 60)

        label = entry.relative_path
        max_chars = int(cell.width_mm / 1.5)
        if len(label) > max_chars:
            label = "..." + label[-(max_chars - 3) :]

        pdf.set_xy(cell.x_mm, cell.label_y_mm)
        pdf.cell(cell.width_mm, config.label_height_mm, text=label, align="C")

        if progress_callback:
            progress_callback(idx + 1, len(entries))

    pdf.output(str(output_path))
    return rendered_count
