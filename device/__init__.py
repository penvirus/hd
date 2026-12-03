from pathlib import Path
import functools
import re
import time
import uiautomator2

import vision

HAYDAY_ACTIVITY = "com.supercell.hayday/.GameApp"
HAYDAY_PACKAGE = "com.supercell.hayday"
KEYGUARD_RE = re.compile(r"KeyguardServiceDelegate\s+showing=(true|false)")
ANCHOR_TEMPLATE = (
    Path(__file__).resolve().parent.parent / "templates" / "hud" / "anchor.png"
)


@functools.lru_cache(maxsize=1)
def get_device() -> uiautomator2.Device:
    return uiautomator2.connect()


def is_locked(d) -> bool:
    out = d.shell("dumpsys window policy").output
    match = KEYGUARD_RE.search(out)
    return match is not None and match.group(1) == "true"


def unlock() -> None:
    """Wake and unlock the device."""
    d = get_device()
    d.screen_on()

    if not is_locked(d):
        return
    time.sleep(0.5)

    w, h = d.window_size()
    d.swipe(w // 2, int(h * 0.85), w // 2, int(h * 0.25), 0.25)
    time.sleep(0.5)

    if is_locked(d):
        raise RuntimeError("Lockscreen still showing after swipe")

def lock() -> None:
    """Lock the device."""
    d = get_device()
    d.screen_off()


def launch() -> None:
    """Launch app."""
    d = get_device()
    d.shell(f"am start --user current -S -n {HAYDAY_ACTIVITY}")


def terminate() -> None:
    """Terminate app."""
    d = get_device()
    d.press("home")
    time.sleep(1.0)

    d.shell(f"am force-stop --user current {HAYDAY_PACKAGE}")


def screenshot(path: Path) -> None:
    """Take a screenshot."""
    d = get_device()
    d.screenshot(str(path))


def wait_until_ready(
    timeout: float = 25.0, interval: float = 0.5
) -> tuple[int, int, float]:
    """Poll screenshots until the HUD anchor is visible."""
    d = get_device()
    deadline = time.monotonic() + timeout

    while time.monotonic() < deadline:
        frame = d.screenshot(format="opencv")
        if match := vision.find_template(frame, ANCHOR_TEMPLATE):
            return match
        time.sleep(interval)

    raise TimeoutError(f"Timed out after {timeout:.1f}s waiting for the HUD anchor")
