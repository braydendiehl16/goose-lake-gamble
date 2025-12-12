## Project Specification

### Goal
The goal of Furman Goose Gamble is to create a fun, choice-based game where the player must guide a Furman goose safely across the lake. The project demonstrates probability, decision-making, and game logic in both **Python terminal** and **web-based interfaces**.

### MVP Features

1. Allow the player to make choices to move the goose across the lake (via ENTER/Space in terminal or buttons in the web app).  
2. Hidden probability system determines whether each move is safe or dangerous.  
3. Win/loss tracking and real-time balance updates.  
4. Multiple platforms: playable in the terminal with emojis, or in a web browser with a visual goose animation.

### Technical Requirements

- Use Python functions to organize game logic.  
- Use conditionals (`if/elif/else`), loops, and randomness (`random` library).  
- Implement session or in-memory state to track player balance and game progress.  
- Use **Flask** for the web app version, including routes for deposit, start, move, and cash out.  
- Use HTML/CSS/JS for the interactive web interface.  
- Maintain a clean project structure (`main.py` for terminal version, `web_app.py` for web app version).  
- Run inside a properly configured Python environment with Flask installed for the web app.

### Success Criteria

- [ ] The player can make choices that affect the goose’s journey in both terminal and web app versions.  
- [ ] The probability system correctly determines outcomes and payouts.  
- [ ] Wins, losses, and current balance are tracked and displayed correctly.  
- [ ] Web app provides a responsive, visually clear interface with animations and buttons.  
- [ ] Code is clean, readable, and modular.  
- [ ] README.md is complete, professional, and accurately describes both versions of the game.  
