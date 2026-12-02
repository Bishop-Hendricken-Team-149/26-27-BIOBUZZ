# Background modal watcher: ESC-only on Recovered/startup modals (never WM_CLOSE).
import ctypes, time, sys
user32 = ctypes.windll.user32
WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
dur = float(sys.argv[1]) if len(sys.argv) > 1 else 240
t0 = time.time()
def cb(hwnd, l):
    if user32.IsWindowVisible(hwnd):
        b = ctypes.create_unicode_buffer(256); user32.GetWindowTextW(hwnd, b, 256)
        c = ctypes.create_unicode_buffer(256); user32.GetClassNameW(hwnd, c, 256)
        if "Recovered" in b.value or (c.value == "Qt683QWindowIcon" and b.value == "Fusion360"):
            user32.PostMessageW(hwnd, 0x0100, 0x1B, 0); user32.PostMessageW(hwnd, 0x0101, 0x1B, 0)
            print("ESC ->", hwnd, b.value, flush=True)
    return True
while time.time() - t0 < dur:
    user32.EnumWindows(WNDENUMPROC(cb), 0)
    time.sleep(0.5)
