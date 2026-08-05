import sys
from pathlib import Path

import pytest

from extcolors.command import build_parser, main

DATA_DIR = Path(__file__).resolve().parent / "data"


def test_format_image():
    args = build_parser().parse_args(["image.png", "-f", "image"])
    assert args.format == [("image", True)]


def test_format_long_and_equals_forms():
    parser = build_parser()
    assert parser.parse_args(["image.png", "--format", "image"]).format == [
        ("image", True)
    ]
    assert parser.parse_args(["image.png", "--format=image"]).format == [
        ("image", True)
    ]


def test_format_gpl_with_name():
    args = build_parser().parse_args(
        ["image.png", "--format", "gpl", "custom_gpl_name"]
    )
    assert args.format == [("gpl", "custom_gpl_name")]


def test_format_case_insensitive():
    args = build_parser().parse_args(["image.png", "-f", "IMAGE"])
    assert args.format == [("image", True)]


def test_format_multiple():
    args = build_parser().parse_args(
        ["image.png", "-f", "image", "-f", "gpl", "custom_name"]
    )
    assert args.format == [("image", True), ("gpl", "custom_name")]


def test_format_omitted_defaults_to_none():
    args = build_parser().parse_args(["image.png"])
    assert args.format is None


def test_format_invalid_raises():
    with pytest.raises(SystemExit):
        build_parser().parse_args(["image.png", "-f", "invalid"])


def test_format_too_many_arguments_raises():
    with pytest.raises(SystemExit):
        build_parser().parse_args(["image.png", "-f", "image", "a", "b"])


def test_main_outputs_multiple_formats(tmp_path, monkeypatch):
    data_path = DATA_DIR / "16x16_8x8_black_square_transparent_border.png"
    custom = tmp_path / "custom"
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "extcolors",
            str(data_path),
            "-s",
            "-f",
            "image",
            str(custom),
            "-f",
            "gpl",
            str(custom),
        ],
    )
    main()
    assert Path(f"{custom}.png").exists()
    gpl = Path(f"{custom}.gpl")
    assert gpl.exists()
    assert gpl.read_text().startswith("GIMP Palette\n")


def test_main_default_filename_when_unnamed(tmp_path, monkeypatch):
    data_path = DATA_DIR / "16x16_8x8_black_square_transparent_border.png"
    monkeypatch.setattr(sys, "argv", ["extcolors", str(data_path), "-s", "-f", "image"])
    monkeypatch.chdir(tmp_path)
    main()
    outputs = list(tmp_path.glob("16x16_8x8_black_square_transparent_border-*.png"))
    assert len(outputs) == 1
