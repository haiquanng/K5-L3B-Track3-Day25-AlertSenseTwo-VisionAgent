"""Hình học box & thống kê. Hệ chuẩn duy nhất: [xmin, ymin, xmax, ymax] trong 0–1000."""
from __future__ import annotations

import math

from .constants import ABSTAIN_REASONS, BOX_AREA_MAX, BOX_AREA_MIN, DECISIONS


def is_finite_number(value) -> bool:
    return type(value) is int or (isinstance(value, float) and math.isfinite(value))


def _has_box_coordinates(box) -> bool:
    return isinstance(box, (list, tuple)) and len(box) == 4 and all(map(is_finite_number, box))


def iou(box_a, box_b) -> float:
    """IoU của 2 box [xmin, ymin, xmax, ymax] (cùng hệ toạ độ).

    - Trả 0.0 nếu một trong hai box là None / rỗng / suy biến (diện tích 0).
    - Kết quả nằm trong [0, 1].
    """
    if not _has_box_coordinates(box_a) or not _has_box_coordinates(box_b):
        return 0.0
    ax1, ay1, ax2, ay2 = box_a
    bx1, by1, bx2, by2 = box_b
    aw, ah = ax2 - ax1, ay2 - ay1
    bw, bh = bx2 - bx1, by2 - by1
    if min(aw, ah, bw, bh) <= 0:
        return 0.0
    overlap_w = max(0, min(ax2, bx2) - max(ax1, bx1))
    overlap_h = max(0, min(ay2, by2) - max(ay1, by1))
    intersection = overlap_w * overlap_h
    return intersection / (aw * ah + bw * bh - intersection)


def box_area_ratio(box) -> float:
    """Tỉ lệ diện tích box (0–1000) so với toàn ảnh."""
    x1, y1, x2, y2 = map(float, box)
    return max(0.0, x2 - x1) * max(0.0, y2 - y1) / 1_000_000.0


def box_errors(box) -> list[str]:
    """Danh sách lỗi của một box chuẩn 0–1000 (rỗng = hợp lệ).

    Quy tắc (theo đề, Bước 5 – quy tắc 2):
      * đúng 4 số (int/float, không phải bool, không NaN)
      * 0 <= xmin < xmax <= 1000 và 0 <= ymin < ymax <= 1000
      * BOX_AREA_MIN < area_ratio < BOX_AREA_MAX
    """
    if not _has_box_coordinates(box):
        return ["box_norm1000 cần đúng 4 số hữu hạn"]
    x1, y1, x2, y2 = box
    if not (0 <= x1 < x2 <= 1000 and 0 <= y1 < y2 <= 1000):
        return ["box_norm1000 sai thứ tự góc hoặc vượt biên 0–1000"]
    if not BOX_AREA_MIN < box_area_ratio(box) < BOX_AREA_MAX:
        return ["diện tích box_norm1000 ngoài khoảng (0.002, 0.90)"]
    return []


def prediction_errors(pred: dict) -> list[str]:
    """Kiểm tra schema + nhất quán abstain/box của 1 dòng prediction (rỗng = hợp lệ).

    Quy tắc 1: abstain == True  -> decision == "ABSTAIN", abstain_reason ∈ ABSTAIN_REASONS,
                                   box_norm1000 là None hoặc [].
    Quy tắc 2: abstain == False -> decision ∈ {APPROVE, REJECT}, abstain_reason là None,
                                   box_norm1000 hợp lệ theo box_errors().
    Cũng yêu cầu: image_id (str), category (str), latency_ms > 0, model_name (str).
    """
    errors = []
    for key in ("image_id", "category", "model_name"):
        value = pred.get(key)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{key} cần là chuỗi không rỗng")
    latency = pred.get("latency_ms")
    if not is_finite_number(latency) or latency <= 0:
        errors.append("latency_ms cần là số hữu hạn dương")

    decision = pred.get("decision")
    reason = pred.get("abstain_reason")
    box = pred.get("box_norm1000")
    abstain = pred.get("abstain")
    if abstain is True:
        if decision != "ABSTAIN":
            errors.append("abstain=true cần decision=ABSTAIN")
        if reason not in ABSTAIN_REASONS:
            errors.append("abstain_reason không hợp lệ")
        if "box_norm1000" not in pred or box not in (None, []):
            errors.append("abstain=true cần box_norm1000 null hoặc []")
    elif abstain is False:
        if decision not in DECISIONS or decision == "ABSTAIN":
            errors.append("abstain=false cần decision=APPROVE hoặc REJECT")
        if "abstain_reason" not in pred or reason is not None:
            errors.append("abstain=false cần abstain_reason null")
        errors.extend(box_errors(box))
    else:
        errors.append("abstain cần là boolean")
    return errors


def wilson_ci(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Khoảng tin cậy Wilson score cho tỉ lệ k/n. n == 0 -> (0.0, 1.0)."""
    if n == 0:
        return 0.0, 1.0
    p = k / n
    z2 = z * z
    denominator = 1 + z2 / n
    center = (p + z2 / (2 * n)) / denominator
    margin = z * math.sqrt(p * (1 - p) / n + z2 / (4 * n * n)) / denominator
    return max(0.0, center - margin), min(1.0, center + margin)
