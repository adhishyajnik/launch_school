import sys

print("Press any key to continue", end="", flush=True)

if sys.platform == "win32":
    import msvcrt as m

    m.getch()
else:
    import termios
    import tty

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

print("Key pressed")
