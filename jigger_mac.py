
import time
import Quartz

INTERVAL_SECONDS = 30
CHECK_INTERVAL = 1
MOVE_PIXELS = 1


def get_idle_seconds():
    return Quartz.CGEventSourceSecondsSinceLastEventType(
        Quartz.kCGEventSourceStateCombinedSessionState,
        Quartz.kCGAnyInputEventType
    )


def get_mouse_position():
    event = Quartz.CGEventCreate(None)
    position = Quartz.CGEventGetLocation(event)

    return position.x, position.y


def move_mouse(x, y):
    event = Quartz.CGEventCreateMouseEvent(
        None,
        Quartz.kCGEventMouseMoved,
        (x, y),
        Quartz.kCGMouseButtonLeft
    )

    Quartz.CGEventPost(
        Quartz.kCGHIDEventTap,
        event
    )


def jiggle_mouse():
    x, y = get_mouse_position()

    move_mouse(x + MOVE_PIXELS, y)
    time.sleep(0.1)
    move_mouse(x, y)


def main():
    print("Mac Mouse Jiggler started")
    print("Press Ctrl+C to stop")

    last_jiggle = time.monotonic() - INTERVAL_SECONDS

    try:
        while True:
            idle_seconds = get_idle_seconds()

            if (
                idle_seconds >= INTERVAL_SECONDS
                and time.monotonic() - last_jiggle >= INTERVAL_SECONDS
            ):
                jiggle_mouse()
                last_jiggle = time.monotonic()

                print(
                    f"Mouse moved. Idle: {idle_seconds:.1f}s",
                    flush=True
                )

            time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        print("\nMouse Jiggler stopped")


if __name__ == "__main__":
    main()

