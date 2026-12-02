import argparse
import os
import shutil
import sys
import time

from . import __version__
from .render import DEFAULT_RAMP, build_frame, ease
from .source import SourceError, open_image


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        prog="asciizoom",
        description="Turn any image into a colored ASCII animation that zooms out from a close-up.",
    )
    parser.add_argument("source", nargs="?", help="image file, http(s) URL, or - to read from stdin")
    parser.add_argument("-c", "--clipboard", action="store_true", help="use the image currently in the clipboard")
    parser.add_argument("-f", "--focus", nargs=2, type=float, default=[0.5, 0.5], metavar=("X", "Y"),
                        help="where the close-up starts, as fractions of width and height (default 0.5 0.5)")
    parser.add_argument("-d", "--duration", type=float, default=10.0, help="seconds the zoom takes (default 10)")
    parser.add_argument("-z", "--zoom", type=float, default=4.0, help="how close the first frame is (default 4)")
    parser.add_argument("-t", "--text", default="", help="word or phrase sprinkled through the picture")
    parser.add_argument("--ramp", default=DEFAULT_RAMP, help="characters from dark to bright")
    parser.add_argument("--mono", action="store_true", help="grayscale instead of color")
    parser.add_argument("--reverse", action="store_true", help="zoom in instead of out")
    parser.add_argument("--fps", type=int, default=30, help="frames per second (default 30)")
    parser.add_argument("--loop", action="store_true", help="repeat until Ctrl+C")
    parser.add_argument("--version", action="version", version="asciizoom " + __version__)
    args = parser.parse_args(argv)
    if args.zoom < 1:
        parser.error("--zoom must be 1 or more")
    if args.duration <= 0:
        parser.error("--duration must be above 0")
    if args.fps < 1:
        parser.error("--fps must be 1 or more")
    if len(args.ramp) < 2:
        parser.error("--ramp needs at least 2 characters")
    return args


def play(image, args, hold=0.8, tail=1.0):
    size = shutil.get_terminal_size((120, 40))
    cols = max(10, size.columns)
    rows = max(5, size.lines - 2)
    start = time.time()
    step = 1.0 / args.fps
    while True:
        begin = time.time()
        elapsed = begin - start
        progress = min(1.0, max(0.0, (elapsed - hold) / args.duration))
        if args.reverse:
            progress = 1.0 - progress
        e = ease(progress)
        zoom = args.zoom + (1 - args.zoom) * e
        frame, count = build_frame(
            image, cols, rows, tuple(args.focus), zoom, e, elapsed,
            text=args.text, ramp=args.ramp, color=not args.mono,
        )
        hud = "\x1b[38;2;255;123;138m t %05.2fs\x1b[0m  \x1b[2mzoom %.2f  letters %s  %d fps\x1b[0m\x1b[K" % (
            elapsed, 1 - 1 / zoom, format(count, ","), args.fps)
        sys.stdout.write("\x1b[H" + frame + hud)
        sys.stdout.flush()
        if elapsed > hold + args.duration + tail:
            return
        time.sleep(max(0.0, step - (time.time() - begin)))


def main(argv=None):
    args = parse_args(argv)
    try:
        image = open_image(args.source, args.clipboard)
    except SourceError as exc:
        print("asciizoom: %s" % exc, file=sys.stderr)
        return 1

    if os.name == "nt":
        os.system("")

    sys.stdout.write("\x1b[?1049h\x1b[?25l\x1b[2J")
    try:
        while True:
            play(image, args)
            if not args.loop:
                break
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\x1b[0m\x1b[?25h\x1b[?1049l")
        sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
