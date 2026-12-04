#module file for dungeon crawler project
import pickle
import sys
import random

def display_title():
    print("\n===== DUNGEON CRAWLER GAME =====")

def display_menu1():
    #display title screen menu
    print("1. New Game")
    print("2. Continue")
    print("3. Quit Game")

def display_menu2():
    #display main command menu
    print("1. Explore Next Room")
    print("2. View Inventory")
    print("3. Use Healing Potion")
    print("4. Save Game")
    print("5. Quit Game")

def display_player(player):
    #display player information
    print(f"Player: {player[0]}")
    print(f"Health: {player[1]}")
    print(f"Gold: {player[2]}")
    print(f"Rooms Explored: {player[3]} / 10\n")

def display_winner(player):
    #display once player has won
    print("\n============================")
    print("      Congratulations!      ")
    print("============================")
    print(f"\n{player[0]} has escaped the dungeon!")
    print(f"Rooms Explored: {player[3]}")
    print(f"Remaining Health: {player[1]}")
    print(f"Total Gold: {player[2]}")
    print("You win!")

def display_loser(player):
    print("\n=====================")
    print("      GAME OVER      ")
    print("=====================")
    print(f"{player[0]} didn't quite make it this time.")
    print(f"Rooms Explored: {player[3]}")
    print(f"Remaining Health: {player[1]}")
    print(f"Total Gold: {player[2]}")

def attack_menu():
    #display during attack phases
    print("\n1. Attack")
    print("2. Run Away")

def save_player(player):
    #saves player to file in binary
    with open("dungeon_save.dat", "wb") as file:
        pickle.dump(player, file)
    print("Your game has been saved.")

def load_player():
    #reads player data saved to binary file
    with open("dungeon_save.dat", "rb") as file:
        player = pickle.load(file)
        return player

def init_player():
    player = []
    #establish player starting values
    name = input("Enter your name: ")
    hp = 100
    gold = 0
    room = 0
    inventory = []
    player.append(name)
    player.append(hp)
    player.append(gold)
    player.append(room)
    player.append(inventory)
    print(f"\nWelcome to the dungeon, {name}!")
    print("You must survive 10 rooms to escape!")
    print("Good Luck!\n")
    return player

def view_inventory(player):
    #displays numbered inventory
    inventory = player[4]
    if len(inventory) < 1:
        print("Your inventory is empty.") 
        print("Keep exploring, maybe there is something useful around here...\n")
    else:
        print("===== Inventory =====")
        for i, item in enumerate(inventory):
            print(f"{i+1}. {item}")
        print(f"Total Items: {len(inventory)}")

def heal_encounter(player):
    print("\nYou walk into the next room...")
    print("You discovered a Healing Potion!")
    inventory = player[4]
    if len(inventory) < 3:
        inventory.append("Healing Potion")
        player[4] = inventory
        print(f"Added Healing Potion to your inventory!")
    elif len(inventory) == 3:
        print("Cannot carry any more of those, moving on...")

def use_potion(player):
    inventory = player[4]
    if len(inventory) > 0:
        print(f"You used a {inventory.pop()}!")
        print("Health Restored: 25")
        player[1] += 25
        if player[1] > 100:
            player[1] = 100
        print(f"Player Health: {player[1]}")
        player[4] = inventory
        print(f"Healing Potions Reamining: {len(inventory)}")
    else:
        print("You don't have any potions to use.")
        print("Keep exploring, maybe there is something useful around here...\n")

def monster_encounter(player):
    monster = random.randint(1,3)
    if monster == 1:
        monster = "Beast"
        monster_hp = 20
        dmg_range = (3, 8)
    elif monster == 2:
        monster = "Cyclops"
        monster_hp = 30
        dmg_range = (5, 10)
    elif monster == 3:
        monster = "Phoenix"
        monster_hp = 40
        dmg_range = (7, 12)

    print("\nYou walk into the next room...")
    print(f"A {monster} appears!")
    print(f"Your Health: {player[1]}")
    print(f"{monster} Health: {monster_hp}")

    while monster_hp > 0 and player[1] > 0:
        attack_menu()
        command = input("\nEnter your choice: ")
        monster_dmg = random.randint(*dmg_range)
        if command == "1":
            player_damage = random.randint(8, 15)
            print(f"\nYou attack the {monster} for {player_damage} damage!")
            monster_hp -= player_damage
            print(f"{monster} Health: {monster_hp}")
            if monster_hp > 0:
                print(f"The {monster} attacks you back for {monster_dmg} damage!")
                player[1] -= monster_dmg
                print(f"Your Health: {player[1]}")
        elif command == "2":
            success = random.randint(1, 2)
            if success == 1:
                print("You safely escaped the danger.")
                break
            elif success == 2:
                print("\nThis fight is not over yet. Take up your arms and fight!")
                print(f"The {monster} attacks you for {monster_dmg} damage while you try to escape!")
                player[1] -= monster_dmg
                print(f"Your Health: {player[1]}")
                continue
        else:
            print("Invalid command. Please try again.")

    if monster_hp <= 0:
        print(f"You have successfully defeated the {monster}")
        player[2] += 10
        print("You have salvaged 10 gold from its corpse.")
    elif player[1] <= 0:
        print("You Died.\nGame Over.")
        

def treasure_encounter(player):
    print("\nYou walk into the next room...")
    print("You discovered a treasure chest!")
    gold = random.randint(10, 30)
    print(f"You found {gold} gold!")
    player[2] += gold
    print(f"Total Gold: {player[2]}")

def empty_room():
    print("\nYou walk into the next room...")
    print("The room is dark and empty. There is nothing here.")
    print("You carry on through the dungeon.")

def explore_next_room(player):
    room_total = player[3] + 1
    player[3] = room_total
    encounter = random.randint(1, 10)
    if encounter >= 1 and encounter <= 4:
        #monster encounter
        monster_encounter(player)
    elif encounter >= 5 and encounter <= 7:
        #Treasure encounter
        treasure_encounter(player)
    elif encounter >= 8 and encounter <= 9:
        #Healing potion encounter
        heal_encounter(player)
    elif encounter == 10:
        #empty room
        empty_room()

def run_game(player):
    while player[3] < 10 and player[1] > 0:
        print("\n===== MAIN MENU =====")
        display_player(player)
        display_menu2()
        command = input("\nEnter your choice: ")
        if command == "1":
            explore_next_room(player)
        elif command == "2":
            view_inventory(player)
        elif command == "3":
            #use a healing potion if one found in inventory, error if none in inventory
            use_potion(player)
        elif command == "4":
            #save game
            save_player(player)
        elif command == "5":
            print("Thanks for playing!")
            sys.exit()
        else:
            print("Invalid command. Please try again.")
    if player[1] > 0:
        display_winner(player)
        sys.exit()
    else:
        display_loser(player)
        return