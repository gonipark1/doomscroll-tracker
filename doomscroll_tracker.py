import time
import win32gui
import win32process
import psutil
from winotify import Notification

# Settings
SOCIAL_MEDIA_KEYWORDS = [
    "instagram", "tiktok", "twitter", "facebook",
    "reddit", "youtube", "x.com", "pinterest",
]
CHECK_INTERVAL = 2        # check every x seconds
RESET_AFTER   = 30 * 60  # reset after x seconds away from social media
NOTIFY_EVERY  = 20 * 60  # notify after x seconds of doomscrolling


doomscroll_seconds = 0
away_seconds   = 0
last_notify_at = 0


def get_active_window_title():
    try:
        hwnd = win32gui.GetForegroundWindow()
        title = win32gui.GetWindowText(hwnd).lower()
        _, pid = win32process.GetWindowThreadProcessId(hwnd)
        exe = psutil.Process(pid).name().lower()
        return title, exe
    except Exception:
        return "", ""


def is_social_media(title, exe):
    for kw in SOCIAL_MEDIA_KEYWORDS:
        if kw in title or kw in exe:
            return True
    return False


print("Doomscroll Tracker running. CTRL+C to stop.")

while True:
    title, exe = get_active_window_title()

    if is_social_media(title, exe):
        doomscroll_seconds += CHECK_INTERVAL
        away_seconds    = 0

        if doomscroll_seconds - last_notify_at >= NOTIFY_EVERY:
            last_notify_at = doomscroll_seconds
            m = doomscroll_seconds // 60
            toast = Notification(
                app_id="Doomscroll tracker",
                title="Doomscroll check",
                msg=f"{m} consecutive minutes on social media. Stop doomscrolling.",
            )
            toast.show()
    else:
        away_seconds += CHECK_INTERVAL

        if away_seconds >= RESET_AFTER:
            doomscroll_seconds = 0
            away_seconds   = 0
            last_notify_at = 0

    time.sleep(CHECK_INTERVAL)