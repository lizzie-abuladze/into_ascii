import io
import os
import sys
import urllib.request

from PIL import Image, ImageGrab

MAX_BYTES = 25 * 1024 * 1024
MAX_SIDE = 1200


class SourceError(Exception):
    pass


def _decode(data):
    try:
        return Image.open(io.BytesIO(data))
    except Exception as exc:
        raise SourceError("could not read an image from that source") from exc


def _from_url(url):
    request = urllib.request.Request(url, headers={"User-Agent": "asciizoom"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            data = response.read(MAX_BYTES + 1)
    except Exception as exc:
        raise SourceError("could not download %s" % url) from exc
    if len(data) > MAX_BYTES:
        raise SourceError("image is larger than 25 MB")
    return _decode(data)


def _from_path(path):
    if not os.path.isfile(path):
        raise SourceError("file not found: %s" % path)
    try:
        return Image.open(path)
    except Exception as exc:
        raise SourceError("could not read an image from %s" % path) from exc


def _from_clipboard():
    try:
        grabbed = ImageGrab.grabclipboard()
    except Exception as exc:
        raise SourceError("clipboard images are not supported on this system") from exc
    if grabbed is None:
        raise SourceError("the clipboard does not contain an image")
    if isinstance(grabbed, list):
        if not grabbed:
            raise SourceError("the clipboard does not contain an image")
        return _from_path(grabbed[0])
    return grabbed


def open_image(source=None, clipboard=False):
    if clipboard:
        image = _from_clipboard()
    elif source == "-":
        image = _decode(sys.stdin.buffer.read(MAX_BYTES + 1))
    elif source and source.startswith(("http://", "https://")):
        image = _from_url(source)
    elif source:
        image = _from_path(source)
    else:
        raise SourceError("give a file path, a URL, - for stdin, or use --clipboard")
    image = image.convert("RGB")
    image.thumbnail((MAX_SIDE, MAX_SIDE))
    return image
