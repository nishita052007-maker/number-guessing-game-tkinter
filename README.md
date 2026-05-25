
# Number Guessing Game 1.0 (Tkinter GUI)

A lightweight, interactive desktop application built in Python that utilizes a **Binary Search Algorithm** to guess a user's secret number between 1 and 100 in the fewest steps possible.

## Features
* **Event-Driven Architecture:** Converted a traditional linear console search loop into individual button event functions using `tkinter`.
* **Dynamic UI Rendering:** Uses `.config()` and variable scope pointers (`global`) to refresh state boundaries and labels live without resetting the window layout.
* **Algorithmic Efficiency:** Guarantees a correct guess within a maximum of 7 attempts ($O(\log n)$ complexity).

## How To Run Locally
1. Ensure you have Python installed.
2. Clone this repository or download the files.
3. Run the script from your terminal:
   ```bash
   python main.py
