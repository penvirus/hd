from pathlib import Path
import functools
import cv2
import numpy as np


@functools.lru_cache(maxsize=64)
def _load_template(path: Path) -> np.ndarray:
    tmpl = cv2.imread(str(path))
    if tmpl is None:
        raise FileNotFoundError(f"Failed to load template: {path}")
    return tmpl


def find_template(
    frame: np.ndarray,
    template_path: Path,
    threshold: float = 0.85,
) -> tuple[int, int, float] | None:
    """Return (center_x, center_y, score) if template matches above threshold."""
    tmpl = _load_template(template_path.resolve())
    h, w = tmpl.shape[:2]
    if frame.shape[0] < h or frame.shape[1] < w:
        return None

    res = cv2.matchTemplate(frame, tmpl, cv2.TM_CCOEFF_NORMED)
    _, max_val, _, max_loc = cv2.minMaxLoc(res)
    if max_val < threshold:
        return None

    cx = max_loc[0] + w // 2
    cy = max_loc[1] + h // 2
    return cx, cy, float(max_val)
