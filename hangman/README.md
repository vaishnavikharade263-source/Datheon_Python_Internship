# Terminal Hangman Game

A simple hangman game that runs in the terminal, written in Python.

## How it works

- The game picks a random word from `google-10000-english-no-swears.txt`.
- You guess one letter at a time.
- Correct letters appear in their positions. Wrong letters cost one chance.
- You have 6 wrong guesses. Repeated letters don't cost a chance.
- A gallows drawing grows with each wrong guess.
- You win by revealing the full word, and lose after 6 wrong guesses.

## Requirements

- Python 3

## How to run

1. Keep `hangman.py` and `google-10000-english-no-swears.txt` in the same folder.
2. Open a terminal in that folder and run:

   ```
   python hangman.py
   ```

3. Type one letter at a time and press Enter.

## What I learned

- Reading a file and choosing a random line with `random.choice`
- Using `strip()` to remove line breaks
- Building the masked word with loops and `if` checks
- Tracking guesses with a list and preventing repeated penalties
- Using a `while` loop with `break` to end the game
