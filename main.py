import os
import keyboard

DOTA_STEAM_URL = "steam://rungameid/570"


def launch_dota():
    """Launch Dota 2 through Steam."""
    os.startfile(DOTA_STEAM_URL)
    print("Launching Dota 2...")


def main():
    print("Press H to launch Dota 2. Press Esc to exit.")
    keyboard.add_hotkey("h", launch_dota)
    keyboard.wait("esc")
    print("Exiting.")


if __name__ == "__main__":
    main()
