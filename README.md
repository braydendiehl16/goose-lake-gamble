## Goose Lake Gamble

A simple emoji-based gambling game where a goose attempts to cross a dangerous lake. Survive each step to multiply your wager!

## Project Overview

Goose Lake Gamble is a mini-game inspired by online “crash” and “crossing” games. There are **two ways to play**:

1. **Terminal-based Python version** — Run directly in your console, interact with the game via text input, and watch simple emoji animations for each step.  
2. **Web-based Flask version** — Play in your browser with a more visual and interactive interface, featuring clickable buttons, a moving goose animation, and a lake with lily pads.

In both versions, the player enters a wager, then decides to risk another step across the lake or cash out before drowning. Each successful step increases the payout multiplier, but every move carries a chance of instant loss.

This project demonstrates randomness, game state management, user interaction, and simple UI design in Python and Flask.

## Features

- Wager-based gameplay — Enter a dollar amount and risk it step-by-step  
- Increasing multiplier — Each successful step multiplies your stake  
- Cash-out mechanic — Take your winnings or risk it all  
- Two versions available:
  - Terminal version — Emoji-based lake and simple terminal animation
  - Web app version — Visual goose animation, interactive lily pads, and real-time balance updates
- Death animation — Goose falls when losing a step  

## Installation

### Terminal Version
- Clone this repository
- Ensure Python 3.x is installed
- Run `python main.py`
- No additional packages are required

### Web App Version
- Ensure Python 3.x is installed
- Install Flask: `pip install flask`
- Run `web_app.py` 
- Open your browser and go to `http://127.0.0.1:5000/`

## Usage

### Terminal Version
1. Run `python main.py`
2. Enter your wager when prompted
3. Press ENTER to move forward across the lake
4. Type C and press ENTER to cash out safely
5. Survive all steps to win the maximum payout

### Web App Version
1. Run the Flask app: `python app.py`
2. Open your browser at `http://127.0.0.1:5000/`
3. Deposit funds using the input box
4. Enter a stake amount and click “Start Run”
5. Click “Cash Out” to collect winnings or press Space/Enter to advance the goose
6. Watch the goose animation across lily pads and see real-time updates to your balance

## Credits

- **Brayden Diehl**  
- **Roman Ditraglia**  
- AI Tools Used: ChatGPT (OpenAI)  
- Additional thanks to Furman University’s geese for inspiration
