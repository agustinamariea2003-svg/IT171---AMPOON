# Initial positions
player_x = 0
player_y = 0
treasure_x = 5
treasure_y = 3
game_running = True

print(f"Find the treasure at ({treasure_x}, {treasure_y})!")

# Game loop
while game_running:
    move = input("Enter move (w/a/s/d to move, q to quit): ")

    # Update player position based on input
    if move == "w":  # Move up
        player_y += 1
    elif move == "s":  # Move down
        player_y -= 1
    elif move == "a":  # Move left
        player_x -= 1
    elif move == "d":  # Move right
        player_x += 1
    elif move == "q":  # Quit the game
        print("Exiting the game...")
        game_running = False
        continue
    else:
        print("Invalid move. Please use w/a/s/d to move or q to quit.")
        continue

    # Print the player's position
    print(f"Player position: ({player_x}, {player_y})")

    # Check if the player has found the treasure
    if player_x == treasure_x and player_y == treasure_y:
        print("Congratulations! You found the treasure!")
        game_running = False

# For bonus points, let's change the player's coordinates to your name's first letter (e.g., 'A' -> 1)
player_x = ord("A") - ord("A")  # Converts 'A' to 0
player_y = ord("A") - ord("A")  # Similar for the first letter of the first name

# For bonus points, change treasure's x coordinate to the number of the last letter of your last name
treasure_x = ord("d") - ord("a") + 1  # If the last name ends with 'd'
