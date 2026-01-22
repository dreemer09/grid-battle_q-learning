# Infinite Time Regressor Knight

![demo](https://github.com/user-attachments/assets/339a6d13-4ec1-4032-8acb-0b3b76c0f415)

**Infinite Time Regressor Knight** is a Pygame-based simulation that utilizes **Q-Learning (Reinforcement Learning)** to train an AI agent (the Hero) to defeat a boss (the Villain).

Drawing inspiration from "regressor" tropes in fiction, the Hero "remembers" previous timelines (game loops) by storing experience in a Q-Table. Over many regressions, the Hero learns to dodge attacks, time their strikes, and utilize distinct attack patterns to defeat the wizard.

## Project Overview

* **The Agent (Hero):** A knight that learns optimal moves through trial and error. It can move, wait, perform normal attacks, or charge up heavy attacks.
* **The Environment (Villain):** A boss with programmed behaviors (Wait, Move, Attack, Charge, Heavy Attack). It telegraphs attacks using "Danger Tiles."
* **The Brain (Q-Matrix):** The agent uses a Q-Table to value actions based on the current state.
    * **State:** Hero Position, Villain Position, Empowered Status, Boss Charged Status, Danger Zone presence, and Villain Intent.
    * **Reward System:** Positive rewards for hitting the boss; negative rewards for getting hit, missing, or wasting time.

## 🛠️ Prerequisites

* **Python 3.12**
* **Pygame 2.5.6**
* **Numpy 2.4.0**

To install requirements:
```bash
pip install -r requirements.txt
```

## How to Run

1.  Ensure your `assets` and `log` folders are set up
2.  Run the script:
    ```bash
    python yuusha.py
    ```
3.  **Observation:** You do not control the Knight. The AI controls it.
    * At first, the Knight will act randomly (flailing, missing, dying often).
    * Watch the **"Regressions"** counter. As it increases, the Knight will begin to "learn" which actions yield rewards.
    * The **UI on the right** displays the Q-Values for the current state. Green values (`>>`) indicate the AI's current chosen best action.

## Q-Learning Parameters

You can tweak the learning behavior by modifying the constants at the top of the script:

* **ALPHA (Learning Rate):** - How quickly the agent adopts new information. High values make it change strategy fast; low values make it focus on long-term established history.
* **GAMMA (Discount Factor):** - How much the agent cares about future rewards versus immediate ones.
* **EPSILON (Exploration Rate):** - The chance the agent takes a random action instead of the best known one.

## Logic & States

The agent makes decisions based on a tuple state returned by `agent.status()`:
1.  **Hero Grid Pos (X, Y)**
2.  **Villain Grid Y**
3.  **Empowered?** (Can deal extra damage?)
4.  **Villain Charged?** (Is the boss about to nuke the field?)
5.  **Standing in Danger?** (Is the tile red?)
6.  **Villain Intent** (What is the boss planning?)

## Saving & Loading

* The game automatically saves the Q-Table to `log/x.pkl` whenever a run finishes.

* When you restart the script, it loads `x.pkl` so the Knight retains the knowledge from previous sessions. To reset the Knight's memory, simply delete the `x.pkl` file.
