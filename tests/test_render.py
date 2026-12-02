from PIL import Image

from asciizoom.render import build_frame, ease, view_box


def test_ease_endpoints():
    assert ease(0) == 0
    assert ease(1) == 1
    assert ease(-1) == 0
    assert ease(2) == 1


def test_view_box_full_view_is_not_empty():
    left, top, right, bottom = view_box((400, 300), 80, 30, (0.5, 0.5), 1.0, 1.0)
    assert right > left and bottom > top


def test_view_box_close_up_is_smaller_than_full():
    close = view_box((400, 300), 80, 30, (0.5, 0.5), 4.0, 0.0)
    full = view_box((400, 300), 80, 30, (0.5, 0.5), 1.0, 1.0)
    assert (close[2] - close[0]) < (full[2] - full[0])


def test_frame_has_one_line_per_row_and_letters():
    image = Image.new("RGB", (100, 100), (200, 180, 160))
    frame, count = build_frame(image, 40, 10, (0.5, 0.5), 1.0, 1.0)
    assert frame.count("\n") == 10
    assert count > 0


def test_black_image_has_no_letters():
    image = Image.new("RGB", (100, 100), (0, 0, 0))
    _, count = build_frame(image, 40, 10, (0.5, 0.5), 1.0, 1.0)
    assert count == 0


def test_mono_has_no_color_difference():
    image = Image.new("RGB", (50, 50), (255, 0, 0))
    frame, _ = build_frame(image, 20, 5, (0.5, 0.5), 1.0, 1.0, color=False)
    assert "\x1b[38;2;255;0;0m" not in frame
