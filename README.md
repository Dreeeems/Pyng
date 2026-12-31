# 🏓 Pyng

A two-player Pong game made with Python and Pygame. It's my first Python project!

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-CE-2E7D32)

## ✨ Features

- 👥 Two players on the same keyboard
- 🎯 Score counter, first to 10 points wins

## 🎮 Controls

| Player              | Up  | Down |
| ------------------- | --- | ---- |
| ⬅️ Player 1 (left)  | `Z` | `S`  |
| ➡️ Player 2 (right) | `↑` | `↓`  |

Click **Restart** at the end of a game to play again.

> Player 1's keys are designed for an AZERTY keyboard.

## 🚀 Getting started

You need [Python 3](https://www.python.org/downloads/).

1. Clone or download this repository.
2. Install Pygame:

   ```bash
   pip install pygame-ce
   ```

3. Run the game from the project folder:

   ```bash
   python game.py
   ```

## 📁 Project structure

```
pyng/
├── game.py        # The whole game
├── README.md
└── sounds/
    ├── click.wav  # Bounce sound
    ├── sd_0.wav   # Victory sound
    └── game.mp3   # Background music
```

## 🧠 What I learned

- How a game loop works: events, update, draw
- Moving objects at the same speed on any computer with delta time
- Detecting collisions between a ball and a paddle
- Displaying text and playing sounds

## 🗺️ Credits

- [Music by Cosmac](https://opengameart.org/content/8-bit-concentration-loop)
- [Bounce by Qubodup](https://opengameart.org/content/click)
- [Victory by Dizzy Crow](https://opengameart.org/content/8-bit-sound-fx)
