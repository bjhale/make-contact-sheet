from .models import CellPosition, SheetConfig

HEADER_HEIGHT_MM = 10.0


def compute_cell_size(config: SheetConfig) -> tuple[float, float]:
    """Return (cell_width_mm, cell_total_height_mm) including label space."""
    usable_width = (
        config.paper_size.width_mm
        - 2 * config.margin_mm
        - (config.columns - 1) * config.gutter_mm
    )
    cell_width = usable_width / config.columns
    cell_total_height = cell_width + config.label_height_mm
    return cell_width, cell_total_height


def compute_rows_per_page(config: SheetConfig, cell_total_height: float) -> int:
    """How many rows fit on one page."""
    header = HEADER_HEIGHT_MM if config.title else 0.0
    usable_height = config.paper_size.height_mm - 2 * config.margin_mm - header
    rows = int(usable_height // (cell_total_height + config.gutter_mm))
    return max(rows, 1)


def generate_cell_positions(
    total_items: int, config: SheetConfig
) -> list[tuple[int, CellPosition]]:
    """Return list of (page_index, CellPosition) for each item."""
    cell_width, cell_total_height = compute_cell_size(config)
    rows_per_page = compute_rows_per_page(config, cell_total_height)
    cells_per_page = rows_per_page * config.columns
    header_offset = HEADER_HEIGHT_MM if config.title else 0.0
    thumbnail_height = cell_width  # square cells

    positions = []
    for i in range(total_items):
        page = i // cells_per_page
        index_in_page = i % cells_per_page
        row = index_in_page // config.columns
        col = index_in_page % config.columns

        x = config.margin_mm + col * (cell_width + config.gutter_mm)
        y = config.margin_mm + header_offset + row * (cell_total_height + config.gutter_mm)

        positions.append((
            page,
            CellPosition(
                x_mm=x,
                y_mm=y,
                width_mm=cell_width,
                height_mm=thumbnail_height,
                label_y_mm=y + thumbnail_height + 1.0,
            ),
        ))

    return positions
