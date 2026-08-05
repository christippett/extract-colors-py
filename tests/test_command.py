import sys
from pathlib import Path

import pytest

from extcolors.command import build_parser, main

DATA_DIR = Path(__file__).resolve().parent / "data"


def test_format_image():
    args = build_parser().parse_args(["image.png", "-f", "image"])
    assert args.format == ["image"]


def test_format_long_and_equals_forms():
    parser = build_parser()
    assert parser.parse_args(["image.png", "--format", "image"]).format == ["image"]
    assert parser.parse_args(["image.png", "--format=image"]).format == ["image"]


def test_format_choices():
    parser = build_parser()
    for choice in ("image", "gpl", "colorslurp"):
        assert parser.parse_args(["image.png", "-f", choice]).format == [choice]


def test_format_multiple():
    args = build_parser().parse_args(["image.png", "-f", "image", "-f", "gpl"])
    assert args.format == ["image", "gpl"]


def test_format_omitted_defaults_to_none():
    args = build_parser().parse_args(["image.png"])
    assert args.format is None


def test_format_invalid_raises():
    with pytest.raises(SystemExit):
        build_parser().parse_args(["image.png", "-f", "invalid"])


def test_format_extra_token_rejected():
    with pytest.raises(SystemExit):
        build_parser().parse_args(["image.png", "-f", "image", "extra"])


def test_main_outputs_multiple_formats(tmp_path, monkeypatch):
    data_path = DATA_DIR / "16x16_8x8_black_square_transparent_border.png"
    monkeypatch.setattr(
        sys, "argv", ["extcolors", str(data_path), "-s", "-f", "image", "-f", "gpl"]
    )
    monkeypatch.chdir(tmp_path)
    main()
    stem = data_path.stem
    assert Path(f"{stem} [palette].png").exists()
    gpl = Path(f"{stem}.gpl")
    assert gpl.exists()
    assert gpl.read_text().startswith("GIMP Palette\n")


def test_main_outputs_colorslurp(tmp_path, monkeypatch):
    data_path = DATA_DIR / "16x16_8x8_black_square_transparent_border.png"
    monkeypatch.setattr(
        sys, "argv", ["extcolors", str(data_path), "-s", "-f", "colorslurp"]
    )
    monkeypatch.chdir(tmp_path)
    main()
    assert Path(f"{data_path.stem}.cscollection").exists()
