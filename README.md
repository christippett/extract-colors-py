# extract-colors-py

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

![gameboy.png](data:image/webp;base64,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)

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

![gameboy-result-default.png](data:image/png;base64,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)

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

![example_fully_transparent.png](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAYAAACqaXHeAAAAAXNSR0IArs4c6QAAALZJREFUeJzt27ENg1AMAFE+YpCIGdh/AmZA2SQZgQpe8e9qF6eTCzce++f4LROzagFNAbSApgBaQFMALaDZ7gau7zneEHmKuztn+g0ogBbQFEALaAqgBTQF0AKaAmgBTQG0gKYAWkBTAC2gKYAW0BRAC2gKoAU0BdACmgJoAU0BtICmAFpAUwAtoCmAFtAUQAtoCqAFNAXQApoCaAFNAbSApgBaQDP6G5ycAmgBTQG0gKYAWkDzB1ITB2s/v1roAAAAAElFTkSuQmCC)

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

![example_partially_transparent.png](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAYAAACqaXHeAAAAAXNSR0IArs4c6QAAAK9JREFUeJzt27EJgFAMAFEVBxFncD9xct1AbOQV/65NiuNIm3nfjnsamEULaAqgBTQF0AKaAmgBzfph5/rd4l/Ot+HwF1AALaApgBbQFEALaAqgBTQF0AKaAmgBTQG0gKYAWkBTAC2gKYAW0BRAC2gKoAU0BdACmgJoAU0BtICmAFpAUwAtoCmAFtAUQAtoCqAFNAXQApoCaAFNAbSAZu5vcHAKoAU0BdACmgJoAc0DvrsEaxduZEAAAAAASUVORK5CYII=)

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
