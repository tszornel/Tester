
import time
import random
import ctypes
from ctypes import wintypes

INTERVAL_SECONDS = 30
ULONG_PTR = ctypes.c_ulonglong


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", wintypes.LONG),
        ("dy", wintypes.LONG),
        ("mouseData", wintypes.DWORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]


class INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("mi", MOUSEINPUT),
    ]


class INPUT(ctypes.Structure):
    _fields_ = [
        ("type", wintypes.DWORD),
        ("u", INPUT_UNION)
    ]


INPUT_MOUSE = 0
MOUSEEVENTF_MOVE = 0x0001

user32 = ctypes.WinDLL("user32", use_last_error=True)

user32.SendInput.argtypes = (
    wintypes.UINT,
    ctypes.POINTER(INPUT),
    ctypes.c_int,
)

user32.SendInput.restype = wintypes.UINT


def move_relative(dx, dy):

    imp = INPUT()
    imp.type = INPUT_MOUSE
    imp.u.mi.dx = dx
    imp.u.mi.dy = dy
    imp.u.mi.mouseData = 0
    imp.u.mi.dwFlags = MOUSEEVENTF_MOVE
    imp.u.mi.time = 0
    imp.u.mi.dwExtraInfo = 0

    result = user32.SendInput(
        1,
        ctypes.byref(imp),
        ctypes.sizeof(INPUT),
    )

    if result != 1:
        raise ctypes.WinError(ctypes.get_last_error())


def jiggle_mouse():
    move_relative(1, 0)
    time.sleep(0.1)
    move_relative(-1, 0)


def main():
    print("Skrypt działa. Naciśnij Ctrl + C aby zatrzymać")

    try:
        while True:
            jiggle_mouse()
            time.sleep(INTERVAL_SECONDS)
            print("Wykonano operację")

    except KeyboardInterrupt:
        print("\nZatrzymano skrypt")


if __name__ == "__main__":
    main()

