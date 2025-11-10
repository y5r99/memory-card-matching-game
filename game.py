# Initial commit: Set up basic structure for the memory card game

print("Memory Card Matching Game - Initial Setup")

# Now, we'll add the grid creation logic for the game

import tkinter as tk

# Create the main window for the game
root = tk.Tk()
root.title("Memory Card Matching Game")
root.geometry("400x400")

# Set up the grid for cards (4x4 grid for this example)
grid_size = 4
cards = []

# Create a function to generate a simple grid of buttons
def create_grid():
    for i in range(grid_size):
        row = []
        for j in range(grid_size):
            card = tk.Button(root, text="*", width=10, height=3, command=lambda i=i, j=j: flip_card(i, j))
            card.grid(row=i, column=j, padx=5, pady=5)
            row.append(card)
        cards.append(row)

# Function to flip the card (displaying a simple * for now)
def flip_card(i, j):
    card = cards[i][j]
    card.config(text="X")  # Change text to "X" when clicked (just a placeholder for now)

# Set up the game grid
create_grid()

# Start the game
root.mainloop()
