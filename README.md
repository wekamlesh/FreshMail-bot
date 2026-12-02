# FreshMail Bot

FreshMail Bot reads [command.txt](command.txt) and types each line into the window you select. It presses Enter after each line. In a text editor, Enter starts a new line. In a chat app, it may send the message.

## Try it in a text editor

1. Open a terminal in the project folder, alongside [main.py](main.py). With Python 3.14 and uv installed, run the setup command below. It creates the project environment and installs PyAutoGUI, the library that types on your behalf.

   ```sh
   uv sync --locked
   ```

2. Save the following example in `command.txt`. Put one entry on each line. The bot trims spaces and tabs from both ends and skips blank lines and lines that begin with `#` after trimming.

   ```text
   # My first test
   Hello from FreshMail Bot!
   This is the second line.
   ```

3. Open a blank document in a text editor. Return to the terminal and start the bot from the project folder so it can find `command.txt`.

   ```sh
   uv run main.py
   ```

4. During the five-second countdown, place the mouse pointer over the editable part of the blank document and leave it there. The bot clicks that spot once before typing. Keep that window selected while the bot runs. You should see the two example sentences appear five seconds apart. After the final Enter, the bot waits another five seconds and prints a completion message in the terminal.

## Stop the bot

Move the mouse pointer to a corner of your primary screen and leave it there. PyAutoGUI checks the pointer on its next mouse or keyboard action and stops the bot if the pointer is in the corner.

## Adjust the timing

Near the top of `main.py`, change `START_DELAY_SECONDS` to give yourself more time to select the window. Change `INTERVAL_SECONDS` to adjust how long the bot waits after each entry. Both values default to five seconds.
