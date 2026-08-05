<img alt="extract-colors-py" src="docs/extcolors.png" width="70%" />
<br />

Command-line tool to extract colors from an image.
The result will presented in two formats, text and image.

The text result will provide the usage of each color in the number of pixels and percentage.
While the image will provide a palette for a visual representation.

## Installation

### With uv (Recommended)

To install the command-line tool globally:

```bash
$ uv tool install git+https://github.com/christippett/extcolors
```

To add it as a dependency to your project:

```bash
$ uv add git+https://github.com/christippett/extcolors
```

### Manually

1. Download repository as zip.
2. Unpack zip into folder.
3. Enter folder.
4. Run the following command:

```bash
$ uv pip install .
```

## Usage

### Input - Console

To use the application provide a path to the image that the application should extract colors from.
In the following example the image is in the folder we are executing the command and the name of the image is `gameboy.png`:

```bash
$ extcolors gameboy.png
```

In this example `gameboy.png` refers to the following [image](https://dribbble.com/shots/1056595-Gameboy-Free-PSD) created by [Rebecca Machamer](https://dribbble.com/rebeccamachamer).

![gameboy.png](docs/gameboy.png)

### Input - Script

To use the application provide a path to the image that the colors should be extracted from.
In the following example the image is in the folder we are executing the command and the name of the image is `gameboy.png`:

```python
>>> import extcolors
>>> colors, pixel_count = extcolors.extract_from_path("gameboy.png")
>>> print(colors)
[((0, 172, 170), 386062), ((245, 245, 245), 59559), ((82, 90, 92), 17824), ((102, 184, 52), 15080), ((236, 27, 111), 1302), ((255, 180, 0), 137), ((241, 148, 185), 36)]
```

There is also the option to use an image already loaded through [pillow](https://python-pillow.org/).

```python
>>> import extcolors
>>> import PIL
>>> img = PIL.Image.open("gameboy.png")
>>> colors, pixel_count = extcolors.extract_from_image(img)
>>> print(colors)
[((0, 172, 170), 386062), ((245, 245, 245), 59559), ((82, 90, 92), 17824), ((102, 184, 52), 15080), ((236, 27, 111), 1302), ((255, 180, 0), 137), ((241, 148, 185), 36)]
```

### Output - Text

When the application is done it will output information about the
execution. The information contains the extracted colors presented in
the RGB color space along with their occurrence rate. When the output
is sent to a terminal each color is shown with a colored swatch using
ANSI escape codes; when the output is piped or redirected the plain
text below is produced.

Requesting an output format with `-f` replaces the text output with
the file output.

Output based on `gameboy.png`:

```text
rgb(0, 172, 170)  	   80.4% [80.4%]
rgb(245, 245, 245)	   12.4% [92.8%]
rgb(82, 90, 92)   	    3.7% [96.6%]
rgb(102, 184, 52) 	    3.1% [99.7%]
rgb(236, 27, 111) 	    0.3% [100.0%]
rgb(255, 180, 0)  	    0.0% [100.0%]
rgb(241, 148, 185)	    0.0% [100.0%]
```

### Output - Image

Optionally when the application is done it can create an image which
will contain the colors that where extracted sorted based on their
occurrence rate, wrapping from  from left to right.

The image will use the name of the original image with the suffix
` [palette]` and a `.png` extension.

```bash
$ extcolors gameboy.png -f image
```

This results in the file `gameboy [palette].png`.

![gameboy_result_default.png](docs/gameboy_result_default.png)

### Output - GIMP Color Palette

Optionally when the application is done it can create a GIMP color
palette. The colors that where extracted will sorted based in the
palette based on their occurrence rate.

The palette and the file will use the name of the original image.

```bash
$ extcolors gameboy.png -f gpl
```

### Output - ColorSlurp Palette

Optionally when the application is done it can create a
[ColorSlurp](https://colorslurp.com/) palette (`.cscollection`) that can be
imported into the ColorSlurp application. The colors will be sorted in the
palette based on their occurrence rate.

The file will use the name of the original image.

```bash
$ extcolors gameboy.png -f colorslurp
```

![colorslurp_palette.png](docs/colorslurp_palette.png)

---

Multiple formats can be output in a single run by providing the
`-f` / `--format` flag multiple times:

```bash
$ extcolors gameboy.png -f image -f gpl
```

This results in the files `gameboy [palette].png` and `gameboy.gpl`.

## Additional Options

Generated output from the command-line argument `extcolors --help`.

```text
usage: extcolors [-h] [--version] [-t [N]] [-l [N]] [-f FORMAT] PATH

Extract colors from a specified image. Colors are grouped based on visual
similarities using the CIE76 formula.

positional arguments:
  PATH

options:
  -h, --help           show this help message and exit
  --version            show program's version number and exit
  -t, --tolerance [N]  Group colors to limit the output and give a better
                       visual representation. Based on a scale from 0 to 100.
                       Where 0 won't group any color and 100 will group all
                       colors into one. Tolerance 0 will bypass all
                       conversion. Defaults to 25.
  -l, --limit [N]      Upper limit to the number of extracted colors presented
                       in the output.
  -f, --format FORMAT  Output the result to a file in the given format. Can be
                       used multiple times to output multiple formats.
```

## Known Issues

### Transparency

The support for images with transparency is limited. Colors that are
fully transparent will be filtered out and will not be counted towards
the colors in the result. Colors that have any level of transparency
other than zero will be kept but the transparency will not be considered
when comparing colors. If a more accurate result is desired the
recommendation would be to apply a background color and perform a
blend in an external application before extracting the colors.

#### Example - Full Transparency

The following image is 64 by 64 pixels large. The image consists of a
border that is eight pixels wide and a fully transparent center.

![example_fully_transparent.png](docs/example_fully_transparent.png)

Extracting colors from the image results in following where one can
observe how the fully transparent pixels are removed from the
percentage count.

```text
Extracted colors:
(34, 32, 52)   : 100.00% (1792)

Pixels in output: 1792 of 4096
```

#### Example - Partial Transparency

The following image is 64 by 64 pixels large. The image consists of
a border that is eight pixels wide and a center that has the same color
as the border but with the alpha value set to 50% transparency.

![example_partially_transparent.png](docs/example_partially_transparent.png)

Extracting colors from the image results in following where one can
observe how the semi transparent color has been combined with the fully
opaque color as the transparency was disregarded when the two
colors were compared.

```text
Extracted colors:
(34, 32, 52)   : 100.00% (4096)

Pixels in output: 4096 of 4096
```

### Performance

When an image contains a large amount of different colors, which most do, the performance slows to a halt.
If the grouping of colors is not desired/required then a workaround is to set the tolerance levels to zero.
Setting the tolerance to specifically zero will make the application skip any comparisons from being made and
become a simple counter resulting in much greater speeds.

Example, an image (3840x2160) containing about 340k unique colors will take two hours to complete
with a tolerance level of 32 (the default value). However with a tolerance level of zero it will take ten seconds.
