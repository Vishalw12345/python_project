# A beginner-friendly text adventure about searching for a hidden treasure.


def forest_path(player_name):
    """Guide the player through the forest."""
    print("\nYou enter a dense forest, where an old river flows between the trees.")
    print("1. Follow the river")
    print("2. Climb a tree")

    choice = input("What do you do? Enter 1 or 2: ").strip()
    while choice not in ("1", "2"):
        choice = input("Please enter 1 or 2: ").strip()

    if choice == "1":
        print("\nThe river leads you to a stone doorway hidden behind a waterfall.")
        print("You step inside and discover the legendary treasure!")
        print(f"Congratulations, {player_name}!")
        return True
    else:
        print("\nFrom the tree, you spot a trail leading to an ancient stone doorway.")
        print("1. Follow the trail")
        print("2. Climb down and leave the forest")

        choice = input("What do you do? Enter 1 or 2: ").strip()
        while choice not in ("1", "2"):
            choice = input("Please enter 1 or 2: ").strip()

        if choice == "1":
            print("\nYou follow the trail and find the legendary treasure!")
            print(f"Congratulations, {player_name}!")
            return True
        else:
            print("\nYou leave the forest without finding the treasure.")
            return False


def cave_path(player_name):
    """Guide the player through the mysterious cave."""
    print("\nYou enter a mysterious cave. It is too dark to see.")
    print("1. Light a torch")
    print("2. Proceed in the dark")

    choice = input("What do you do? Enter 1 or 2: ").strip()
    while choice not in ("1", "2"):
        choice = input("Please enter 1 or 2: ").strip()

    if choice == "1":
        print("\nThe torch reveals a safe path to a room filled with treasure!")
        print(f"You found the legendary treasure, {player_name}!")
        return True
    else:
        print("\nYou cannot see the rocks ahead and lose your way in the cave.")
        print("Your adventure has ended.")
        return False


def start_game():
    """Start one adventure and return whether the player won."""
    print("\nWelcome, explorer! A legendary treasure is hidden in this ancient land.")
    player_name = input("What is your name? ").strip()
    if not player_name:
        player_name = "Explorer"

    print(f"\nGood luck, {player_name}!")
    print("Choose where to begin:")
    print("1. Explore the dark forest")
    print("2. Enter the mysterious cave")

    choice = input("Enter 1 or 2: ").strip()
    while choice not in ("1", "2"):
        choice = input("Please enter 1 or 2: ").strip()

    if choice == "1":
        return forest_path(player_name)
    else:
        return cave_path(player_name)


def main():
    """Play again when the player chooses to start another adventure."""
    playing = True
    while playing:
        start_game()
        answer = input("\nWould you like to play again? (y/n): ").strip().lower()
        while answer not in ("y", "n"):
            answer = input("Please enter y or n: ").strip().lower()

        if answer == "n":
            playing = False

    print("\nThanks for playing!")


if __name__ == "__main__":
    main()
