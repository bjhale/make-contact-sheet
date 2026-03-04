from pathlib import Path

from .models import ImageEntry

SUPPORTED_EXTENSIONS: set[str] = {".svg"}


def scan_directory(
    directory: Path, extensions: set[str] | None = None
) -> list[ImageEntry]:
    """Recursively find image files in directory, sorted by relative path."""
    if extensions is None:
        extensions = SUPPORTED_EXTENSIONS

    entries = []
    for path in sorted(directory.rglob("*")):
        if path.is_file() and path.suffix.lower() in extensions:
            entries.append(
                ImageEntry(
                    absolute_path=path,
                    relative_path=str(path.relative_to(directory)),
                )
            )
    return entries
