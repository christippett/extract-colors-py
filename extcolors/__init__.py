import collections
import itertools as itools
from dataclasses import dataclass
from typing import Any, Dict, List, Sequence

from convcolors import rgb_to_lab
from PIL import Image

from extcolors import difference

__version__ = "1.0.0"

DEFAULT_TOLERANCE = 25
DEFAULT_LIMIT = 0.99

RGB = Sequence[int]


@dataclass
class Color:
    rgb: RGB | None
    lab: Any | None
    count: int
    compressed: bool = False

    def __lt__(self, other: "Color"):
        return self.count < other.count


def extract_from_image(
    img: Image.Image, tolerance: int = DEFAULT_TOLERANCE, limit: float = DEFAULT_LIMIT
):
    pixels = _load(img)
    pixel_count = len(pixels)
    pixels = _filter_fully_transparent(pixels)
    pixels = _strip_alpha(pixels)
    colors: list[Color] = _count_colors(pixels)
    colors = _compress(colors, tolerance)

    if limit > 1:
        limit = min(int(limit), len(colors))
        colors = colors[:limit]
    elif limit > 0 and limit < 1:
        limit = limit * pixel_count
        cumulative_sum = itools.takewhile(
            lambda i: i < limit,
            itools.accumulate([color.count for color in colors]),
        )

        index_limit = len(list(cumulative_sum)) + 1
        colors = colors[:index_limit]

    color_list = [(color.rgb, color.count) for color in colors]

    return color_list, pixel_count


def extract_from_path(
    path: str, tolerance: int = DEFAULT_TOLERANCE, limit: float | None = None
):
    img = Image.open(path)  # type: ignore
    return extract_from_image(img, tolerance, limit or 0)


def _load(img: Image.Image) -> List[RGB]:
    img = img.convert("RGBA")
    if hasattr(img, "get_flattened_data"):
        return list(img.get_flattened_data())  # type: ignore
    return list(img.getdata())  # type: ignore


def _filter_fully_transparent(pixels: List[RGB]) -> List[RGB]:
    return [p for p in pixels if p[3] > 0]


def _strip_alpha(pixels: List[RGB]) -> List[RGB]:
    return [(p[0], p[1], p[2]) for p in pixels]


def _count_colors(pixels: List[RGB]):
    counter: Dict[RGB, int] = collections.defaultdict(int)
    for color in pixels:
        counter[color] += 1

    colors: List[Color] = []
    for rgb, count in counter.items():
        lab = rgb_to_lab(rgb)  # type: ignore
        colors.append(Color(rgb=rgb, lab=lab, count=count))  # type: ignore

    return colors


def _compress(colors: List[Color], tolerance: int):
    colors.sort(reverse=True)

    if tolerance <= 0:
        return colors

    i = 0
    while i < len(colors):
        larger = colors[i]

        if not larger.compressed:
            j = i + 1
            while j < len(colors):
                smaller = colors[j]

                if (
                    not smaller.compressed
                    and difference.cie76(larger.lab, smaller.lab) < tolerance  # type: ignore
                ):
                    larger.count += smaller.count
                    smaller.compressed = True

                j += 1
        i += 1

    colors = [color for color in colors if not color.compressed]
    colors.sort(reverse=True)

    return colors
