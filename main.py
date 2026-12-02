import time  # Provides sleep(), which pauses the script for a number of seconds.
from pathlib import Path  # Represents file paths and provides methods to read files.

import pyautogui  # Sends keyboard input to whichever window has focus.

pyautogui.FAILSAFE = True  # Move the mouse to a screen corner to stop at the next PyAutoGUI call.

COMMANDS_FILE = Path("command.txt")  # Read the supplied command list from the current folder.
START_DELAY_SECONDS = 5  # Give the user time to point at the target input field.
INTERVAL_SECONDS = 3  # Pause after submitting each command.


def load_commands(file_path: Path) -> list[str]:  # Take a file path and return a list of commands.
    if not file_path.exists():  # Check that the command file is present before reading it.
        raise FileNotFoundError(f"Commands file not found: {file_path}")  # Report which file is missing.

    commands = []  # Collect the commands in the order they appear in the file.
    file_text = file_path.read_text(encoding="utf-8")  # Read the complete file as text.
    for line in file_text.splitlines():  # Visit each line without its newline character.
        command = line.strip()  # Remove spaces and tabs from both ends.
        if not command or command.startswith("#"):  # A blank line or a comment contains no command.
            continue  # Move on to the next line.
        commands.append(command)  # Keep this command for typing later.
    return commands  # Give the completed list back to the caller.


def run_automation(commands: list[str]) -> None:  # Type and submit each command in order.
    print(f"Starting in {START_DELAY_SECONDS} seconds. Move your mouse over the field where you want to type.")  # Prompt the user.
    time.sleep(START_DELAY_SECONDS)  # Give the user time to position the mouse.
    pyautogui.click()  # Click at the current pointer position so the field can receive keyboard input.

    total = len(commands)  # Count the commands so progress can be shown as a fraction.
    for number, command in enumerate(commands, start=1):  # Pair each command with a number starting at 1.
        print(f"Typing command {number}/{total}: {command}")  # Show which command is about to be typed.
        pyautogui.typewrite(command)  # Type the command into the focused input field.
        pyautogui.press("enter")  # Press Enter to submit it.
        if number < total:  # Show a waiting message when another command is coming.
            print(f"Waiting for {INTERVAL_SECONDS} seconds before the next command...")  # Announce the pause.
        time.sleep(INTERVAL_SECONDS)  # Pause after every submission, including the last one.
    print("All commands have been executed.")  # Tell the user the loop has finished.


if __name__ == "__main__":  # Start the bot when this file is run directly.
    try:  # Handle errors from reading the file or typing commands.
        commands = load_commands(COMMANDS_FILE)  # Read the list before sending any keyboard input.
        if commands:  # A nonempty list means there is something to type.
            run_automation(commands)  # Send the commands to the selected window.
        else:  # The file contained only blank lines or comments, or was empty.
            print("No commands to execute. Please check the commands file.")  # Explain why typing was skipped.
    except Exception as error:  # Catch errors such as a missing file or a PyAutoGUI safety stop.
        print(f"Error: {error}")  # Display the reason the bot stopped.
