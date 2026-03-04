import logging
from pathlib import Path

import cairosvg

logger = logging.getLogger(__name__)


def render_svg_to_png(
    svg_path: Path, output_width: int = 300, output_height: int = 300
) -> bytes | None:
    """Render an SVG file to PNG bytes. Returns None on failure."""
    try:
        return cairosvg.svg2png(
            url=str(svg_path),
            output_width=output_width,
            output_height=output_height,
            unsafe=True,
        )
    except Exception as e:
        logger.warning("Failed to render %s: %s", svg_path, e)
        return None


def render_to_png(
    path: Path, output_width: int = 300, output_height: int = 300
) -> bytes | None:
    """Dispatch rendering based on file extension."""
    suffix = path.suffix.lower()
    if suffix == ".svg":
        return render_svg_to_png(path, output_width, output_height)
    logger.warning("Unsupported format: %s", path)
    return None
