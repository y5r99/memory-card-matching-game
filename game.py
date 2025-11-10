# Initial commit: Set up basic structure for the memory card game

print("Memory Card Matching Game - Initial Setup")

# Now, we'll add the grid creation logic for the game

import tkinter as tk
import random

# Create the main window for the game
root = tk.Tk()
root.title("Memory Card Matching Game")
root.geometry("400x400")

# Set up the grid for cards (4x4 grid for this example)
grid_size = 4
cards = []
values = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']  # Pair of values
random.shuffle(values)  # Shuffle the card values to randomize their positions

# Create a function to generate a simple grid of buttons
def create_grid():
    for i in range(grid_size):
        row = []
        for j in range(grid_size):
            card = tk.Button(root, text="*", width=10, height=3, command=lambda i=i, j=j: flip_card(i, j))
            card.grid(row=i, column=j, padx=5, pady=5)
            row.append(card)
        cards.append(row)

# Keep track of flipped cards
flipped_cards = []
flipped_card_positions = []

# Function to flip the card
def flip_card(i, j):
    card = cards[i][j]
    # Only flip the card if it is not already flipped
    if card['text'] == "*":
        card.config(text=values[i * grid_size + j])  # Show the value of the card

        # Track the flipped card
        flipped_cards.append(card)
        flipped_card_positions.append((i, j))

        # If two cards are flipped, check if they match
        if len(flipped_cards) == 2:
            root.after(500, check_match)

# Function to check if the flipped cards match
def check_match():
    global flipped_cards, flipped_card_positions
    card1, card2 = flipped_cards
    i1, j1 = flipped_card_positions[0]
    i2, j2 = flipped_card_positions[1]

    # If the cards match, leave them face up
    if card1['text'] == card2['text']:
        flipped_cards = []  # Reset flipped cards
        flipped_card_positions = []
    else:
        # If the cards do not match, flip them back after a short delay
        card1.config(text="*")
        card2.config(text="*")
        flipped_cards = []  # Reset flipped cards
        flipped_card_positions = []

# Set up the game grid
create_grid()

# Start the game
root.mainloop()
