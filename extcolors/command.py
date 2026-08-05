import argparse
import dataclasses
import json
import math
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple, cast

from PIL import Image, ImageDraw

from extcolors import (
    DEFAULT_LIMIT,
    DEFAULT_TOLERANCE,
    RGB,
    __version__,
    extract_from_path,
)


@dataclass
class ColorSlurpPalette:
    name: str
    version: int
    colors: List[Dict[str, str]]


ColorList = List[Tuple[RGB, int]]


def print_result(colors: ColorList, pixel_count: int):
    print("Extracted colors:")
    color_count = pixel_count
    cumulative_total = 0
    for color in colors:
        rgb = str(color[0])
        count = color[1]
        cumulative_total += count
        cumulative_percentage = cumulative_total / pixel_count
        percentage = "{:.2f}".format((float(count) / float(color_count)) * 100.0)
        print(
            f"{rgb:15}:{percentage:>7}% [{round(cumulative_percentage * 100, 2)}] ({count})"
        )

    print(f"\nPixels in output: {color_count} of {pixel_count}")


def image_result(colors: ColorList, size: int, filename: str, extension: str = "png"):
    columns = 5
    width = int(min(len(colors), columns) * size)
    height = int((math.floor(len(colors) / columns) + 1) * size)

    result = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    canvas = ImageDraw.Draw(result)
    for idx, color in enumerate(colors):
        x = int((idx % columns) * size)
        y = int(math.floor(idx / columns) * size)
        canvas.rectangle([(x, y), (x + size - 1, y + size - 1)], fill=color[0])

    result.save(f"{filename}.{extension}", "PNG")


def gimp_color_palette_result(colors: ColorList, filename: str, palette: str):
    with open(f"{filename}.gpl", "w", encoding="utf-8") as file:
        file.write(f"GIMP Palette\nName: {palette}\n")
        for color in colors:
            rgb = color[0]
            file.write(f"{rgb[0]}\t{rgb[1]}\t{rgb[2]}\n")


def export_colorslurp_collection(colors: ColorList, filename: str, palette: str):
    cscollection = ColorSlurpPalette(name=palette, version=1, colors=[])
    for rgb, _ in colors:
        cscollection.colors.append({
            "r": str(round(rgb[0] / 255, 8)),
            "g": str(round(rgb[1] / 255, 8)),
            "b": str(round(rgb[2] / 255, 8)),
            "a": "1.0",
            "name": "",
        })
    with open(f"{filename}.cscollection", "w", encoding="utf-8") as file:
        file.write(json.dumps(dataclasses.asdict(cscollection)))


def parse_tolerance(v: str):
    value = float(v)
    if value < 0 or value > 100:
        raise argparse.ArgumentTypeError(f"{value} isn't a integer between 0 and 100")
    return value


def parse_limit(v: str):
    value = float(v)
    if value < 0:
        raise argparse.ArgumentTypeError(f"{value} isn't a positive number")
    return value


FORMAT_CHOICES = ("image", "gpl", "colorslurp")


class FormatAction(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        fmt = values[0].lower()
        if fmt not in FORMAT_CHOICES:
            raise argparse.ArgumentError(self, f"invalid format: {values[0]}")
        if len(values) > 2:
            raise argparse.ArgumentError(
                self, f"too many arguments for format: {' '.join(values)}"
            )
        name = values[1] if len(values) == 2 else True
        formats = getattr(namespace, self.dest, None)
        if formats is None:
            formats = []
            setattr(namespace, self.dest, formats)
        formats.append((fmt, name))


def build_parser():
    parser = argparse.ArgumentParser(
        description="Extract colors from a specified image. "
        "Colors are grouped based on visual similarities using the CIE76 formula."
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("path", metavar="PATH")
    parser.add_argument(
        "-t",
        "--tolerance",
        nargs="?",
        type=parse_tolerance,
        default=DEFAULT_TOLERANCE,
        const=DEFAULT_TOLERANCE,
        metavar="N",
        help="Group colors to limit the output and give a better visual representation. "
        "Based on a scale from 0 to 100. Where 0 won't group any color and 100 will group all colors into one. "
        "Tolerance 0 will bypass all conversion. "
        "Defaults to {}.".format(DEFAULT_TOLERANCE),
    )
    parser.add_argument(
        "-l",
        "--limit",
        nargs="?",
        type=parse_limit,
        default=DEFAULT_LIMIT,
        metavar="N",
        help="Upper limit to the number of extracted colors presented in the output.",
    )
    parser.add_argument(
        "-s",
        "--silence",
        action="store_true",
        help="Silences the default output. Doesn't effect any other output option.",
    )
    parser.add_argument(
        "-f",
        "--format",
        action=FormatAction,
        nargs="+",
        metavar="FORMAT [NAME]",
        help="Output the result to a file in the given format: "
        "image, gpl or colorslurp. A name for the file can be supplied. "
        "Can be used multiple times to output multiple formats.",
    )
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    path = Path(args.path)
    palette_name = path.stem
    timestamp = datetime.now().strftime("%Y-%m-%d %H%M%S")
    filename = f"{palette_name}-{timestamp}"

    colors, pixel_count = extract_from_path(str(path), args.tolerance, args.limit)
    colors = cast(ColorList, colors)
    if not args.silence:
        print_result(colors, pixel_count)
    if args.format:
        for fmt, name in args.format:
            if isinstance(name, str):
                fp = Path(name)
                filename = str(fp.parent / fp.stem)
            else:
                filename = f"{palette_name}-{timestamp}"
            if fmt == "image":
                image_result(colors, size=150, filename=filename)
            elif fmt == "gpl":
                gimp_color_palette_result(colors, filename=filename, palette=palette_name)
            elif fmt == "colorslurp":
                export_colorslurp_collection(
                    colors, filename=filename, palette=palette_name
                )
