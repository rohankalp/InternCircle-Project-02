# Test Cases

I used these checks while testing the project.

## Number guessing game

| Test | Input / action | Expected result |
|---|---|---|
| 1 | Enter a valid guess between 1 and 100 | The program checks the guess and displays Too high, Too low, or Correct |
| 2 | Enter letters such as `hello` | It displays a message asking for a whole number; the attempt is not used |
| 3 | Press Enter without typing anything | It asks for a valid whole number; the attempt is not used |
| 4 | Enter `0` or `101` | It asks for a number from 1 to 100; the attempt is not used |
| 5 | Enter a wrong valid guess | The attempt is counted and 10 points are deducted |
| 6 | Use all 5 attempts without guessing correctly | It shows the correct number and the final score |
| 7 | Choose `y` after a round | A new round starts with a newly selected number |
| 8 | Choose `n` after a round | It returns to the main menu |

## Word counter

| Test | Input / action | Expected result |
|---|---|---|
| 1 | Choose option 2 and press Enter for the file name | It reads `sample.txt` and displays the word counts |
| 2 | Enter the name of an existing text file | It reads that file and displays its word counts |
| 3 | Enter a file name that does not exist | It displays a helpful file-not-found message |
| 4 | Use words with capital letters and punctuation | It counts the words in lowercase without punctuation |
| 5 | Use an empty text file | It displays zero total words and zero unique words |

## Main menu

| Test | Input | Expected result |
|---|---|---|
| 1 | Enter `1` | Opens the guessing game |
| 2 | Enter `2` | Opens the word counter |
| 3 | Enter `3` | Closes the program |
| 4 | Enter another value | Displays an invalid-option message and shows the menu again |
