import os
import platform


class Terminal:
    RESET = "\033[0m"
    BLUE = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    GRAY = "\033[90m"

    @staticmethod
    def clear():
        os.system("cls" if os.name == "nt" else "clear")

    @staticmethod
    def banner(version):
        Terminal.clear()
        print(Terminal.BLUE + r"""
  _______ _    _ _______  _____
 |__   __| |  | |__   __|  |  __ \
    | |  | |  | |  | |     | |  | |
    | |  | |  | |  | |     | |  | |
    | |  | |__| |  | |     | |__| |
    |_|   \____/   |_|     |_____/

        DESKTOP DEVICE ENGINE
""" + Terminal.RESET)

        print(f" TWRP CLI DESKTOP v{version}")
        print(f" Platform: {platform.system()} {platform.machine()}")
        print("=" * 52)

    @staticmethod
    def pause():
        input("\nPress ENTER to continue...")
