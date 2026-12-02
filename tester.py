
import ctypes
import time

INTERVAL_SECONDS = 30
CHECK_INTERVAL = 1
MOVE_PIXELS = 1

cg = ctypes.CDLL(
    "/System/Library/Frameworks/"
    "CoreGraphics.framework/CoreGraphics"
)

cf = ctypes.CDLL(
    "/System/Library/Frameworks/"
    "CoreFoundation.framework/CoreFoundation"
)


class CGPoint(ctypes.Structure):
    _fields_ = [
        ("x", ctypes.c_double),
        ("y", ctypes.c_double)
    ]


cg.CGEventCreate.argtypes = [ctypes.c_void_p]
cg.CGEventCreate.restype = ctypes.c_void_p

cg.CGEventGetLocation.argtypes = [ctypes.c_void_p]
cg.CGEventGetLocation.restype = CGPoint

cg.CGEventCreateMouseEvent.argtypes = [
    ctypes.c_void_p,
    ctypes.c_uint32,
    CGPoint,
    ctypes.c_uint32
]

cg.CGEventCreateMouseEvent.restype = ctypes.c_void_p

cg.CGEventPost.argtypes = [
    ctypes.c_uint32,
    ctypes.c_void_p
]

cg.CGEventPost.restype = None

cg.CGEventSourceSecondsSinceLastEventType.argtypes = [
    ctypes.c_int32,
    ctypes.c_uint32
]

cg.CGEventSourceSecondsSinceLastEventType.restype = (
    ctypes.c_double
)

cf.CFRelease.argtypes = [ctypes.c_void_p]
cf.CFRelease.restype = None


def get_idle_seconds():
    return cg.CGEventSourceSecondsSinceLastEventType(
        0,
        0xFFFFFFFF
    )


def get_mouse_position():
    event = cg.CGEventCreate(None)

    if not event:
        raise RuntimeError("Cannot create event")

    position = cg.CGEventGetLocation(event)
    cf.CFRelease(event)

    return position


def move_mouse(x, y):
    event = cg.CGEventCreateMouseEvent(
        None,
        5,
        CGPoint(x, y),
        0
    )

    if not event:
        raise RuntimeError("Cannot create mouse event")

    cg.CGEventPost(0, event)
    cf.CFRelease(event)


def jiggle_mouse():
    position = get_mouse_position()

    move_mouse(
        position.x + MOVE_PIXELS,
        position.y
    )

    time.sleep(0.1)

    move_mouse(position.x, position.y)


def main():
    print("Mac Mouse Jiggler started", flush=True)

    last_jiggle = time.monotonic() - INTERVAL_SECONDS

    try:
        while True:
            idle = get_idle_seconds()

            if (
                idle >= INTERVAL_SECONDS
                and time.monotonic() - last_jiggle
                >= INTERVAL_SECONDS
            ):
                jiggle_mouse()
                last_jiggle = time.monotonic()

                print(
                    f"Mouse moved. Idle: {idle:.1f}s",
                    flush=True
                )

            time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        print("\nMouse Jiggler stopped")


if __name__ == "__main__":
    main()

