# Tests

## Running the tests
All the tests can be run with one command from the project folder, using : python test_main.py in the terminal.
This runs every test file in the `tests` folder. 
At the moment there are 40 tests for this program.
All the tests can be run with one command from the project folder: python test_main.py


## How the program was tested
The tests were written with `unittest`, the testing module included in Python.
There is one test file for each file in `src`. 
This makes it easy to find where a problem comes from, and it allows the tests of a single file to be run on their own, when using : python -m unittest tests.test_converter

Before the automated tests were written, each file was also tested independently in the terminal by calling its functions directly, for example:
python -c "from src.converter import convert_lbs_to_kg; print(convert_lbs_to_kg(176, 'lbs'))"

### Test files
The project contains 6 test files, 40 tests in total.
Each test file and what it checks:

- `test_converter.py` (4 tests): checks the lbs to kg conversion
- `test_flex.py` (8 tests): checks the flex rounding and the min/max limits
- `test_length.py` (8 tests): checks the length adjustments and the rounding
- `test_recommender.py` (6 tests): checks full player profiles, so all the files working together
- `test_style.py` (4 tests): checks the kick point and curve for each style
- `test_validation.py` (10 tests): checks the limits for height, weight and age, and the text answers

Before the automated tests were written, each file was also tested independently in the terminal, by calling its functions directly with `python -c`.


## Why these tests were chosen
For the numbers (height, weight, age), the tests check a normal value, the exact limits and a value just outside the limits. Mistakes usually happen at the limits, for example writing `<` instead of `<=`.

For the styles and the length adjustments there are only a few possible cases, so all of them are tested.

Wrong inputs are tested in every file, to make sure the program gives an error instead of a wrong answer.

The expected results were calculated by hand with the formulas from notes.md.

Two tests in `test_flex.py` come from problems found during development:
- In Python, 1.1 * 50 gives 55.00000000000001 and not 55. Without rounding first, a stiff flex for 50 kg would give 60 instead of 55.
- 82.5 is exactly between 80 and 85. Python's `round()` gives 80 in this case, so the code uses `floor(x + 0.5)` to get 85.

## Examples used in the tests

Full recommendations:

| Height | Weight | Position | Style | Length | Flex pref. | Result |
|---|---|---|---|---|---|---|
| 180 cm | 80 kg | forward | sniper | normal | normal | 145 cm (57.1 in), flex 90, low, toe |
| 180 cm | 80 kg | defense | power | long | stiff | 148 cm (58.3 in), flex 90, high, heel |
| 150 cm | 45 kg | forward | playmaker | short | soft | 121 cm (47.6 in), flex 45, mid, mid |
| 190 cm | 200 lbs | defense | sniper | normal | normal | 155 cm (61.0 in), flex 100, low, toe |

Length:
- 180 cm, forward, normal: 0.81 * 180 = 145.8, rounded down = 145 cm
- 180 cm, defense, normal: 0.81 * 180 + 1 = 146.8, rounded up = 147 cm
- 175 cm, forward, long: 0.81 * 175 + 1 = 142.75, rounded down = 142 cm

Flex:
- 80 kg, stiff: 1.1 * 80 = 88, rounded up = 90
- 80 kg, soft: 88, rounded down = 85
- 75 kg, normal: 82.5, rounded to nearest = 85
- 20 kg, soft: 22, rounded down = 20, but the minimum is 30
- 150 kg, stiff: 165, but the maximum is 150

Validation:
- Height 100 and 210 cm are accepted, 99 and 211 cm give an error
- Weight 19 and 151 kg give an error
- Age 10 is accepted, age 9 gives an error
- Style "  Sniper " is accepted and cleaned to "sniper"
- Position "goalie" gives an error

## Manual tests
`input.py` and `display.py` use the keyboard and the screen, so they were tested by running `python main.py`.
The following was checked:
- The program gives the right stick for a normal player (25, 180, kg, 80, forward, sniper, normal, normal gives 145 cm, flex 90, low, toe)
- Typing text instead of a number asks the question again
- A value out of range shows the error message and asks again
- Typing 3 for the weight unit asks again
- An unknown position like "goalie" asks again
- "  Forward " with spaces and a capital letter is accepted
- Typing "e" or "E" at any question stops the program with "Hockey recommendation stopped."

The answers can also be sent automatically in the Terminal:

```
"25", "180", "1", "80", "forward", "sniper", "normal", "normal" | python main.py
```

## Limits
- `input.py` and `display.py` are only tested manually.
- The tests check that an error happens, but not the exact text of the error message.

## Use of AI
The unit tests were written with the help of an AI assistant.
Each test was reviewed to understand what it checks, the expected values were verified
with the formulas from notes.md, and all the tests were run and passed.