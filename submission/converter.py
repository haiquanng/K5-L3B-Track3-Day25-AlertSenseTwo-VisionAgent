"""converter.py — quy đổi box thô của model về chuẩn DUY NHẤT của Lab 25:
[xmin, ymin, xmax, ymax] trong hệ 0–1000.

Hai hằng số dưới đây khớp kết quả đo trên endpoint Qwen3-VL của nhóm trong
convention_probe.json. Script chấm của TA import trực tiếp file này.
"""

import math

INFERRED_SCALE = "norm1000"
INFERRED_ORDER = "xyxy"


def to_standard_box(raw_box, img_w, img_h):
    """raw_box (4 số theo quy ước của model) -> [xmin, ymin, xmax, ymax] 0–1000 (float).

    - Đổi thứ tự trục theo INFERRED_ORDER, đổi thang đo theo INFERRED_SCALE
      (absolute_pixels: chia cho img_w / img_h rồi × 1000).
    - Sắp xếp lại để xmin <= xmax, ymin <= ymax; clip vào [0, 1000].
    - Trả None nếu model trả toạ độ không hữu hạn.
    """
    coords = [float(v) for v in raw_box]
    if not all(map(math.isfinite, coords)):
        return None
    if INFERRED_ORDER == "xyxy":
        x1, y1, x2, y2 = coords
    elif INFERRED_ORDER == "yxyx":
        y1, x1, y2, x2 = coords
    else:
        raise ValueError(f"Thứ tự toạ độ không hỗ trợ: {INFERRED_ORDER!r}")

    if INFERRED_SCALE == "relative01":
        x1, y1, x2, y2 = (v * 1000 for v in (x1, y1, x2, y2))
    elif INFERRED_SCALE == "absolute_pixels":
        x1, x2 = (v / img_w * 1000 for v in (x1, x2))
        y1, y2 = (v / img_h * 1000 for v in (y1, y2))
    elif INFERRED_SCALE != "norm1000":
        raise ValueError(f"Thang toạ độ không hỗ trợ: {INFERRED_SCALE!r}")

    left, right = sorted((x1, x2))
    top, bottom = sorted((y1, y2))
    return [max(0.0, min(1000.0, v)) for v in (left, top, right, bottom)]
