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
matched_pairs = 0  # Track the number of matched pairs
total_pairs = len(values) // 2  # Total number of pairs in the game

# Score Label (using grid instead of pack)
score_label = tk.Label(root, text="Score: 0", font=("Arial", 16))
score_label.grid(row=grid_size, column=0, columnspan=grid_size, pady=10)

# Timer Label (using grid instead of pack)
timer_label = tk.Label(root, text="Time Left: 30", font=("Arial", 14))
timer_label.grid(row=grid_size + 1, column=0, columnspan=grid_size, pady=10)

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
    global flipped_cards, flipped_card_positions, matched_pairs
    card1, card2 = flipped_cards
    i1, j1 = flipped_card_positions[0]
    i2, j2 = flipped_card_positions[1]

    # If the cards match, leave them face up and increment matched_pairs
    if card1['text'] == card2['text']:
        matched_pairs += 1
        score_label.config(text=f"Score: {matched_pairs}")
        flipped_cards = []  # Reset flipped cards
        flipped_card_positions = []
        check_game_over()  # Check if all pairs are matched
    else:
        # If the cards do not match, flip them back after a short delay
        card1.config(text="*")
        card2.config(text="*")
        flipped_cards = []  # Reset flipped cards
        flipped_card_positions = []

# Function to check if the game is over
def check_game_over():
    if matched_pairs == total_pairs:
        score_label.config(text=f"Congratulations! You matched all pairs!")
        for row in cards:
            for card in row:
                card.config(state="disabled")  # Disable all cards
        restart_button.grid(row=grid_size + 2, column=0, columnspan=grid_size)  # Show the restart button

# Restart button to reset the game
def restart_game():
    global matched_pairs
    matched_pairs = 0
    score_label.config(text="Score: 0")
    random.shuffle(values)  # Shuffle the card values again
    flipped_cards.clear()
    flipped_card_positions.clear()
    
    # Reset all cards to their initial state
    for i in range(grid_size):
        for j in range(grid_size):
            cards[i][j].config(text="*", state="normal")
    restart_button.grid_forget()  # Hide the restart button

    # Restart the timer
    countdown(30)  # Restart the timer with 30 seconds

# Create the restart button (using grid instead of pack)
restart_button = tk.Button(root, text="Restart Game", font=("Arial", 14), command=restart_game)

# Timer countdown function
def countdown(time_left):
    if time_left > 0:
        timer_label.config(text=f"Time Left: {time_left}")
        root.after(1000, countdown, time_left - 1)
    else:
        score_label.config(text="Time's Up!")
        for row in cards:
            for card in row:
                card.config(state="disabled")  # Disable all cards
        restart_button.grid(row=grid_size + 2, column=0, columnspan=grid_size)  # Show the restart button

# Set up the game grid
create_grid()

# Start the countdown timer
countdown(30)  # Start the timer with 30 seconds

# Start the game
root.mainloop()
