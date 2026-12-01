#   SEMESTRAL-WORK-ITE

# Hockey Stick Recommender

A program that recommends a hockey stick (length, flex, kick point and curve) based on the player's height, weight, position and playing style.

## Purpose
Choosing a hockey stick is not easy for beginners or for parents buying a stick for a young player. 
Hockey stores offer many options like length, flex, curve, without explaining which one fits best.
This program asks a few simple questions and gives a recommendation based on common sizing rules.

## Installation

### Requirements
- Python 3 (tested with Python 3.14)
- No external libraries: the program only uses Python's standard library (`math` for rounding and `unittest` for the tests).

### Steps
```
git clone https://github.com/jacobtherrien8/semestral-work-ite.git
cd semestral-work-ite
```

## Usage

### Run the program
```
python main.py
```

The program asks the following questions:

| Question 					| Expected answer 			|
| --------------------------------------------- | ------------------------------------- |
| How old are you?				| 10–99 				|
| What is your height in cm? 			| 100–210 				|
| Do you want to give your weight in kg or lbs? | 1 = kg, 2 = lbs 			|
| What is your weight in kg (or lbs)? 		| 20–150 kg (or the same in lbs)	|
| What position do you play? 			| forward or defense 			|
| What is your playing style? 			| sniper, playmaker or power 		|
| Do you prefer a short, normal or long stick?	| short, normal or long 		|
| Do you prefer a soft, normal or stiff flex? 	| soft, normal or stiff 		|

If an answer is not valid, an error message is shown and the question is asked again.
Typing `e` at any question stops the program.

### Example
```
=== Hockey Stick Recommender ===
Press "e" to exit the program.
How old are you? 25
What is your height in cm? 180
Do you want to give your weight in kg or lbs? (1 = kg, 2 = lbs) 1
What is your weight in kg? 80
What position do you play? (forward/defense) forward
What is your playing style? (sniper/playmaker/power) sniper
Do you prefer a short, normal or long stick? normal
Do you prefer a soft, normal or stiff flex? normal

=== Recommended hockey stick ===
Length     : 145 cm (57.1 in)
Flex       : 90
Kick point : low
Curve      : toe
```

### Run the tests
```
python test_main.py
```

The testing approach and the examples used are explained in [docs/tests.md](docs/tests.md).
The rules and formulas are described in [docs/notes.md](docs/notes.md).

## Project structure
```mermaid
%%{init: {'theme':'neutral'}}%%
flowchart TD
    startNode((" ")) --> showTitle("Show the title and<br>#quot;Press e to exit#quot;")
    showTitle --> askQ

    subgraph inputpy ["input.py"]
        askQ("Ask the next question") --> isExit{"Answer is e?"}
        isExit -- no --> isValid{"Answer valid?"}
        isValid -- no --> showError("Show the error message<br>and ask again")
        showError --> askQ
        isValid -- yes --> saveAnswer("Save the answer<br>(lbs converted to kg)")
        saveAnswer --> allDone{"All 8 questions<br>answered?"}
        allDone -- no --> askQ
    end

    isExit -- yes --> stopped("Print #quot;Hockey recommendation stopped.#quot;")
    stopped --> endStop(((" ")))

    allDone -- yes --> computeLength

    subgraph recommenderpy ["recommender.py"]
        computeLength("Compute the length<br>(length.py)") --> computeFlex("Compute the flex<br>(flex.py)")
        computeFlex --> chooseStyle("Choose the kick point and curve<br>(style.py)")
    end

    chooseStyle --> printStick

    subgraph displaypy ["display.py"]
        printStick("Print the recommended stick")
    end

    printStick --> endMain(((" ")))

    classDef startStyle fill:#000,stroke:#000
    classDef endStyle fill:#000,stroke:#fff,stroke-width:3px
    class startNode startStyle
    class endStop,endMain endStyle
```

## Limitations
- The length and flex rules are approximations based on common sizing advice. They are not an official formula from a manufacturer.
- Note : Flex values above about 110 are rare in stores.
- Goalie sticks are not supported.
- If the weight is given in lbs and is out of range, the error message shows the weight in kg.
- `input.py` and `display.py` are only tested manually.

## Use of AI
Parts of this project, including the unit tests, were written with the help of an AI assistant. 
All the code was reviewed and tested by the author.

## Author
Jacob Therrien