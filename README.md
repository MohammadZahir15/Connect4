# Connect 4

A desktop Connect 4 game built with Python, Tkinter, and Pillow.

## Features

- Graphical Connect 4 board
- Two-player mode
- Single-player mode against an AI
- Turn indicator
- Four-in-a-row win detection
- Draw detection
- Save and Continue
- Scoreboard with wins, draws, and losses
- Player name input
- Separate red and yellow game pieces

## Game Modes

### Two Players

Both players enter their names and take turns placing pieces.

### Play Against AI

The red player plays against an AI opponent controlling yellow.

## Controls

From the main menu:

- **NEW GAME** — starts a new game
- **CONTINUE** — loads the saved game
- **SCOREBOARD** — displays recorded results

During a game:

- Click a numbered button to choose a column.
- Click **save** to save the current game.

## Requirements

- Python 3
- Tkinter
- Pillow

Install Pillow with:

```bash
pip install -r requirements.txt
```

Tkinter is included with standard Python installations on Windows.

## Run

From the project directory:

```bash
python connect4.py
```

## Project Structure

```text
Connect4/
├── connect4.py
├── images/
│   ├── board1.png
│   ├── red_coin.png
│   └── yellow_coin.png
├── screenshots/
│   ├── main-menu.png
│   ├── gameplay.png
│   └── scoreboard.png
├── save
├── scoreboard
├── requirements.txt
├── README.md
└── .gitignore
```

## Technologies

- Python
- Tkinter
- Pillow
- File I/O
- Basic AI decision-making

## Screenshots

### Main Menu

![Connect 4 main menu](screenshots/main-menu.png)

### Gameplay

![Connect 4 gameplay](screenshots/gameplay.png)

### Scoreboard

![Connect 4 scoreboard](screenshots/scoreboard.png)
