# Marcus Holley
# 12/11/2025
# CTI110 Final Project
# A simple text-based dungeon adventure game that uses functions, dictionaries,
# random, and time. The player tries to escape the dungeon by surviving 3 rooms.

import random
import time

# ----- Global dictionary for the main character -----
player = {
    "name": "",
    "health": 100,
    "coins": 0,
    "potions": 1,
    "weapon": "Rusty Sword"
}


# ----- Helper functions -----
def slow_print(text, delay=0.03):
    """Print text one chunk at a time with a small delay."""
    for chunk in text.split(" "):
        print(chunk, end=" ", flush=True)
        time.sleep(delay)
    print()  # newline


def show_status():
    """Display current player stats."""
    print("\n--- Player Status ---")
    print(f"Name   : {player['name']}")
    print(f"Health : {player['health']} ❤️")
    print(f"Coins  : {player['coins']} 🪙")
    print(f"Potions: {player['potions']} 🧪")
    print(f"Weapon : {player['weapon']} ⚔️")
    print("---------------------\n")


def use_potion():
    """Heal the player if they have a potion."""
    if player["potions"] > 0:
        heal_amount = random.randint(15, 30)
        player["health"] += heal_amount
        player["potions"] -= 1
        print(f"You drink a potion and heal {heal_amount} health!")
        print(f"Health is now {player['health']} ❤️")
    else:
        print("You search your bag... but you have no potions left!")


def combat(enemy_name, enemy_health_range, enemy_damage_range, reward_coins):
    """Handle a simple combat encounter."""
    enemy_health = random.randint(*enemy_health_range)
    slow_print(f"A wild {enemy_name} appears with {enemy_health} HP!")

    while enemy_health > 0 and player["health"] > 0:
        show_status()
        choice = input("Do you (A)ttack, (P)otion, or (R)un? ").strip().lower()

        if choice == "a":
            # Player attacks
            damage = random.randint(12, 22)
            if player["weapon"] == "Enchanted Sword":
                damage += 5  # better weapon does more damage

            enemy_health -= damage
            print(f"You strike the {enemy_name} for {damage} damage!")

        elif choice == "p":
            use_potion()

        elif choice == "r":
            # Chance to successfully run away
            if random.random() < 0.5:
                print(f"You manage to escape from the {enemy_name}!")
                return False  # encounter not fully resolved, but player survived
            else:
                print("You try to run, but the enemy blocks your path!")

        else:
            print("You hesitate and do nothing...")

        # Enemy turn if it is still alive
        if enemy_health > 0:
            enemy_damage = random.randint(*enemy_damage_range)
            player["health"] -= enemy_damage
            print(f"The {enemy_name} hits you for {enemy_damage} damage!")
            print(f"Your health is now {player['health']} ❤️\n")

        time.sleep(1)

    if player["health"] <= 0:
        print(f"\nThe {enemy_name} has defeated you...")
        return True  # player died

    # Enemy defeated
    print(f"\nYou defeated the {enemy_name}!")
    player["coins"] += reward_coins
    print(f"You find {reward_coins} coins on the ground.")
    print(f"You now have {player['coins']} coins.\n")
    return False  # player survived


def treasure_room():
    """Random treasure or trap room."""
    slow_print("You step into a small chamber lit by flickering torches.")
    slow_print("In the center is a dusty chest...")

    choice = input("Do you open the chest? (y/n): ").strip().lower()

    if choice == "y":
        roll = random.random()
        if roll < 0.5:
            coins_found = random.randint(10, 30)
            player["coins"] += coins_found
            slow_print(f"The chest is full of coins! You gain {coins_found} 🪙.")
        elif roll < 0.8:
            slow_print("Inside you find a glowing potion. Your potion count increases!")
            player["potions"] += 1
        else:
            damage = random.randint(10, 25)
            player["health"] -= damage
            slow_print("It's a trap! Poisonous gas fills the room.")
            slow_print(f"You take {damage} damage. Ouch!")
    else:
        slow_print("You decide to leave the chest alone. Better safe than sorry.")

    show_status()


def weapon_room():
    """Room where the player can upgrade their weapon."""
    slow_print("You enter an armory filled with old weapons.")
    slow_print("Most are broken, but one sword glows faintly on a pedestal.")

    choice = input("Do you take the glowing sword? (y/n): ").strip().lower()

    if choice == "y":
        player["weapon"] = "Enchanted Sword"
        slow_print("You feel power surge through the blade. Your attacks will be stronger!")
    else:
        slow_print("You keep your current weapon and move on.")

    show_status()


def final_gate():
    """Final room where the player either escapes or fails."""
    slow_print("You reach a huge stone gate covered in runes.")
    slow_print("A stone guardian appears and blocks your exit!")

    died = combat("Stone Guardian", (40, 55), (10, 18), reward_coins=50)

    if died or player["health"] <= 0:
        slow_print("Your journey ends here. The dungeon claims another adventurer...")
        return False
    else:
        slow_print("With the guardian defeated, the gate slowly opens.")
        slow_print("You step into the sunlight, free at last! 🎉")
        slow_print(f"Final score: {player['coins']} coins and {player['health']} health.")
        return True


# ----- Main game flow -----
def main():
    slow_print("Welcome to the Dungeon Escape Adventure!")
    player["name"] = input("What is your character's name? ").strip() or "Hero"

    slow_print(f"\nGreetings, {player['name']}! You wake up in a dark dungeon.")
    slow_print("To escape, you must survive three rooms and defeat the final guardian.\n")
    show_status()

    # Room 1: random event - combat or treasure
    room1 = random.choice(["combat", "treasure"])
    if room1 == "combat":
        died = combat("Goblin", (20, 30), (5, 10), reward_coins=15)
        if died or player["health"] <= 0:
            print("\nGAME OVER")
            return
    else:
        treasure_room()
        if player["health"] <= 0:
            print("\nGAME OVER")
            return

    # Room 2: weapon upgrade
    weapon_room()
    if player["health"] <= 0:
        print("\nGAME OVER")
        return

    # Room 3: guaranteed combat
    died = combat("Dungeon Beast", (30, 45), (8, 14), reward_coins=25)
    if died or player["health"] <= 0:
        print("\nGAME OVER")
        return

    # Final gate
    escaped = final_gate()

    if escaped:
        print("\nCONGRATULATIONS! You escaped the dungeon! 🏆")
    else:
        print("\nGAME OVER")


# Only run main() if this file is executed directly
if __name__ == "__main__":
    main()
