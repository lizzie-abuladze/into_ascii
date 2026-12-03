# asciizoom

Turn any image into a colored ASCII animation in your terminal. It starts as a close-up on one spot, such as a face, and slowly pulls back until the whole picture is visible.

Works with any photo: pets, people, landscapes, logos.

## Install

```
pip install git+https://github.com/lizzie_abuladze/ascii
```

Or from a clone:

```
git clone https://github.com/lizzie-abuladze/into_ascii
cd asciizoom
pip install -e .
```

Requires Python 3.10+ and a terminal with true-color support (Windows Terminal, iTerm2, VS Code, GNOME Terminal, Kitty and most modern terminals).

## Usage

From a file:

```
into_ascii photo.jpg
```

From a URL:

```
asciizoom https://example.com/picture.jpg
```

Paste an image: copy any image (right-click, Copy Image, or take a screenshot to the clipboard), then run:

```
asciizoom --clipboard
```

From stdin:

```
cat photo.jpg | asciizoom -
```

You can also run it without installing the command: `python -m asciizoom photo.jpg`.

## Options

| Option | Meaning |
| --- | --- |
| `-c`, `--clipboard` | use the image in the clipboard |
| `-f X Y`, `--focus X Y` | where the close-up starts, as fractions of the image (0 to 1). Default `0.5 0.5` |
| `-d`, `--duration` | seconds the zoom takes. Default `10` |
| `-z`, `--zoom` | how close the first frame is. Default `4` |
| `-t`, `--text` | a word or phrase sprinkled through the picture |
| `--ramp` | characters from dark to bright |
| `--mono` | grayscale instead of color |
| `--reverse` | zoom in instead of out |
| `--fps` | frames per second. Default `30` |
| `--loop` | repeat until Ctrl+C |

## Examples

Close-up on the upper middle of a portrait, with your name scattered in the picture:

```
asciizoom portrait.jpg --focus 0.5 0.25 --text "hello world"
```

Slow 20 second zoom-out, repeating:

```
asciizoom landscape.jpg --duration 20 --zoom 6 --loop
```

Black and white, using a classic character ramp:

```
asciizoom photo.jpg --mono --ramp " .:-=+*#%@"
```

## Tips

- Pick the focus by looking at the photo: `0.5 0.5` is the center, `0.5 0.2` is the middle near the top.
- A bigger terminal window gives more detail.
- On Linux, clipboard images need `xclip` or `wl-clipboard` installed.

## Development

```
pip install -e ".[dev]"
pytest
```

## License

MIT
