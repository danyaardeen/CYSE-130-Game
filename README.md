# CYSE-130-Game
# CYSE 130 – Text-Based Adventure Game
# Danya Alattar, Abdullah J A A Alharbi, Jana M A A Aljeraisy, Yousef J Y J Altouwaitan, Abdulwahab A A R Hasan, Hussain H A A Makhseed, Nhan Vo

## Project Overview

This project is a Python-based interactive text adventure game developed for CYSE 130. Players navigate through different scenes, interact with characters, complete challenges, collect items, and make decisions that influence the outcome of the story.

The project demonstrates Python programming, modular design, input validation, file handling, cybersecurity principles, and software testing.

## Game Features

- Interactive storyline with multiple endings
- Player choices and decision-making
- Inventory management and item consumption
- Non-player character (NPC) interactions
- Interactive challenges
- Save and load functionality
- Input validation and error handling
- Detection of invalid or modified save files
- Automated unit testing

## Project Files

| File | Description |
|---|---|
| game_engine.py | Controls the main gameplay and player interactions. |
| Story.py | Contains the storyline, scenes, and endings. |
| State.py | Manages and restores the player's game state. |
| NPCS.py | Handles non-player characters and interactions. |
| challenges.py | Contains interactive game challenges. |
| inventory.py | Manages inventory and item usage. |
| security.py | Handles input validation and security functions. |
| save_load.py | Handles saving and loading game progress. |
| test_game.py | Contains automated unit tests. |
| \_\_init\_\_.py | Python package initialization file. |
| README.md | Provides project documentation. |

## Requirements

- Python 3
- VS Code or GitHub Codespaces
- Python standard library

No additional third-party packages are required for the visible testing components.

## How to Run the Game

Open the terminal in the project directory and enter:

`python3 -c "from game_engine import run; run()"`

Follow the instructions displayed in the terminal to navigate the story, complete challenges, and interact with the game.

## Security Features

The game incorporates cybersecurity and secure programming practices, including:

- Validation of user input
- Handling of unexpected or invalid input
- Detection of modified save data
- Handling of invalid save files
- Error handling during file operations
- Validation of restored game states

## Testing

The project uses Python's unittest framework to verify functionality.

To run the automated tests, enter:

`python3 -m unittest test_game -v`

The tests cover functionality including:

- Inventory and item consumption
- Game progression
- Save and load functionality
- Invalid save files
- Save file tampering
- File-writing errors
- Restoring saved progress

### Test Results

| Category | Result |
|---|---|
| Total tests | 12 |
| Passed | 12 |
| Failed | 0 |
| Errors | 0 |
| Overall status | PASS |

All 12 automated unit tests were successfully completed.

## Conclusion

This project demonstrates the application of Python programming and cybersecurity concepts through an interactive text-based adventure game. The modular structure allows different components to work together while maintaining organized, readable, and maintainable code. Automated testing helps verify the functionality and reliability of the game.

