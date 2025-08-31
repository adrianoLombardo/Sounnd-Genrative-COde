import sys
import select

try:  # Unix-specific modules
    import termios
    import tty
    _USE_TERMIOS = True
except ImportError:  # Windows fallback
    import msvcrt
    _USE_TERMIOS = False


class Controls:
    """Handle keyboard controls for interactive parameter tweaking.

    The class puts the terminal into cbreak mode so that key presses can be
    read without waiting for a newline. ``poll`` should be called regularly
    from the audio generation loop. When the user presses ``q`` the ``quit``
    attribute becomes ``True``.

    Keys:
        1/2 - decrease/increase bubble density
        3/4 - decrease/increase thump interval
        5/6 - decrease/increase reverb wetness
        7/8 - decrease/increase filter depth
        q   - request quit
    """

    def __init__(
        self,
        bubble_density: float = 0.5,
        thump_interval: float = 1.0,
        reverb_wetness: float = 0.2,
        filter_depth: float = 0.5,
    ):
        self.bubble_density = bubble_density
        self.thump_interval = thump_interval
        self.reverb_wetness = reverb_wetness
        self.filter_depth = filter_depth
        self.quit = False

        # Interactive control is only available when stdin is a TTY.  In
        # non-interactive environments (e.g. when running tests or piping
        # input), terminal configuration should be left untouched and polling
        # becomes a no-op.
        self._interactive = sys.stdin.isatty()
        if _USE_TERMIOS and self._interactive:
            self._fd = sys.stdin.fileno()
            self._old_settings = termios.tcgetattr(self._fd)
            tty.setcbreak(self._fd)
        else:
            self._fd = None
            self._old_settings = None

    # --- adjustment helpers -------------------------------------------------
    def increase_bubble_density(self, step: float = 0.05) -> None:
        self.bubble_density = min(1.0, self.bubble_density + step)

    def decrease_bubble_density(self, step: float = 0.05) -> None:
        self.bubble_density = max(0.0, self.bubble_density - step)

    def increase_thump_interval(self, step: float = 0.1) -> None:
        self.thump_interval += step

    def decrease_thump_interval(self, step: float = 0.1) -> None:
        self.thump_interval = max(0.1, self.thump_interval - step)

    def increase_reverb_wetness(self, step: float = 0.05) -> None:
        self.reverb_wetness = min(1.0, self.reverb_wetness + step)

    def decrease_reverb_wetness(self, step: float = 0.05) -> None:
        self.reverb_wetness = max(0.0, self.reverb_wetness - step)

    def increase_filter_depth(self, step: float = 0.05) -> None:
        self.filter_depth = min(1.0, self.filter_depth + step)

    def decrease_filter_depth(self, step: float = 0.05) -> None:
        self.filter_depth = max(0.0, self.filter_depth - step)

    # --- polling ------------------------------------------------------------
    def poll(self) -> None:
        """Poll for a single key press and update parameters."""
        if self.quit or not self._interactive:
            return

        if _USE_TERMIOS:
            ready = select.select([sys.stdin], [], [], 0)[0]
            ch = sys.stdin.read(1) if ready else None
        else:
            ch = msvcrt.getwch() if msvcrt.kbhit() else None

        if ch is None:
            return
        if ch == "1":
            self.decrease_bubble_density()
        elif ch == "2":
            self.increase_bubble_density()
        elif ch == "3":
            self.decrease_thump_interval()
        elif ch == "4":
            self.increase_thump_interval()
        elif ch == "5":
            self.decrease_reverb_wetness()
        elif ch == "6":
            self.increase_reverb_wetness()
        elif ch == "7":
            self.decrease_filter_depth()
        elif ch == "8":
            self.increase_filter_depth()
        elif ch.lower() == "q":
            self.quit = True

    def close(self) -> None:
        """Restore terminal configuration."""
        if _USE_TERMIOS and self._interactive and self._fd is not None:
            termios.tcsetattr(self._fd, termios.TCSADRAIN, self._old_settings)


__all__ = ["Controls"]
