from dataclasses import dataclass
from enum import Enum
from pathlib import Path


class PaperSize(Enum):
    LETTER = ("letter", 215.9, 279.4)  # mm
    A4 = ("a4", 210.0, 297.0)

    @property
    def width_mm(self) -> float:
        return self.value[1]

    @property
    def height_mm(self) -> float:
        return self.value[2]


@dataclass(frozen=True)
class SheetConfig:
    columns: int = 4
    paper_size: PaperSize = PaperSize.LETTER
    margin_mm: float = 12.7
    gutter_mm: float = 5.0
    label_font_size: int = 6
    label_height_mm: float = 5.0
    thumbnail_dpi: int = 150
    title: str | None = None


@dataclass(frozen=True)
class ImageEntry:
    absolute_path: Path
    relative_path: str


@dataclass(frozen=True)
class CellPosition:
    x_mm: float
    y_mm: float
    width_mm: float
    height_mm: float
    label_y_mm: float
