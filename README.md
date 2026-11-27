# Project 02 - Number Guessing Game & Word Counter

**Language:** Python 3.10 or newer

## About this project

This project has two small programs in one menu-driven Python application. The first option is a number guessing game. The second option reads a text file and counts how many times each word is used.

## Files in this folder

- `main.py` - the main Python program
- `sample.txt` - a sample text file for testing the word counter
- `SUBMISSION_NOTE.txt` - a short description that can be used while submitting
- `TEST_CASES.md` - test cases to check the program
- `sample_run.txt` - examples of what the program output can look like

## How to run

1. Install Python 3.10 or newer.
2. Extract this project folder.
3. Open the folder in VS Code or a terminal.
4. Run this command:

```bash
python3 main.py
```

The program will show the main menu:

1. Play the number guessing game
2. Count words in a text file
3. Quit

## Number guessing game

- The computer selects a random number from 1 to 100.
- The player gets 5 valid attempts.
- The program displays whether the guess is too high or too low.
- The score starts at 100 and 10 points are reduced for every wrong valid guess.
- Invalid entries and numbers outside the range do not use an attempt.
- The player can play again. The best score is kept while the program is running.

## Word counter

Choose option 2 and enter a text file name. Press Enter to use `sample.txt`. The program reads the file using UTF-8, converts the text to lowercase, removes punctuation, and counts words with `Counter`. It displays the total words, unique words, and up to 10 most common words.

You can also enter the name of another `.txt` file. Keep that file in the project folder, or enter its path.

## Notes

Common words such as `the`, `and`, and `a` can appear near the top of the word-count result. This is normal because the program counts every word and does not remove common words.
