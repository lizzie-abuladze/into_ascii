from PIL import Image

DEFAULT_RAMP = "ilcrxzoaenusmwdbQB@"
DARK_CUTOFF = 22


def ease(t):
    t = min(1.0, max(0.0, t))
    if t < 0.5:
        return 4 * t * t * t
    return 1 - (-2 * t + 2) ** 3 / 2


def view_box(size, cols, rows, focus, zoom, e):
    iw, ih = size
    base = min(cols / iw, rows * 2 / ih)
    scale = base * zoom
    fx = focus[0] * iw * (1 - e) + iw / 2 * e
    fy = focus[1] * ih * (1 - e) + ih / 2 * e
    vw = cols / scale
    vh = rows * 2 / scale
    left = round(fx - vw / 2)
    top = round(fy - vh / 2)
    return left, top, left + max(1, round(vw)), top + max(1, round(vh))


def build_frame(image, cols, rows, focus, zoom, e, elapsed=0.0, text="", ramp=DEFAULT_RAMP, color=True, boost=1.25):
    box = view_box(image.size, cols, rows, focus, zoom, e)
    view = image.crop(box).resize((cols, rows), Image.BILINEAR)
    pixels = list(view.getdata())
    levels = len(ramp)
    out = []
    count = 0
    for r in range(rows):
        last = None
        for c in range(cols):
            red, green, blue = pixels[r * cols + c]
            lum = red * 0.30 + green * 0.59 + blue * 0.11
            if lum < DARK_CUTOFF:
                out.append(" ")
                continue
            ch = ramp[min(levels - 1, int(lum / 256 * levels))]
            if text and (c + r + int(elapsed * 6 * lum / 255)) % 7 == 0:
                ch = text[(c + r) % len(text)]
            if color:
                rgb = (min(255, int(red * boost)), min(255, int(green * boost)), min(255, int(blue * boost)))
            else:
                v = min(255, int(lum * boost))
                rgb = (v, v, v)
            if rgb != last:
                out.append("\x1b[38;2;%d;%d;%dm" % rgb)
                last = rgb
            out.append(ch)
            count += 1
        out.append("\x1b[0m\n")
    return "".join(out), count
