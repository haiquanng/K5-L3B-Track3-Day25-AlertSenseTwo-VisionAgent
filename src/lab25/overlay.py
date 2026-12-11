"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import ImageDraw, ImageFont

from .io_utils import load_image

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    return [round(v * size / 1000) for v, size in zip(box, (img_w, img_h, img_w, img_h))]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    image = load_image(image_path)
    draw = ImageDraw.Draw(image)
    w, h = image.size
    width = max(3, min(w, h) // 160)
    font = ImageFont.load_default(size=max(12, min(w, h) // 45))

    labels = []
    for box, label, color, line_width in ((gold_box, "GOLD", GOLD_COLOR, width + 2),
                                          (pred_box, "PRED", PRED_COLOR, width)):
        if box is None:
            continue
        x1, y1, x2, y2 = norm1000_to_pixels(box, w, h)
        draw.rectangle((min(x1, w - 1), min(y1, h - 1), min(x2, w - 1), min(y2, h - 1)),
                       outline=color, width=line_width)
        labels.append((label, color, x1, y1 if label == "GOLD" else y2))

    if caption:
        labels.append((caption, "white", width, width))
    for label, color, x, y in labels:
        left, top, right, bottom = draw.textbbox((0, 0), label, font=font)
        text_w, text_h = right - left, bottom - top
        x = max(0, min(x, w - text_w - 4))
        y = max(0, min(y, h - text_h - 4))
        draw.rectangle((x, y, x + text_w + 4, y + text_h + 4), fill="black")
        draw.text((x + 2 - left, y + 2 - top), label, fill=color, font=font)

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    image.save(out, format="PNG")
    return out
