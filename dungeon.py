#module file for dungeon crawler project
import pickle
import os
import sys

def display_title():
    print("===== DUNGEON CRAWLER GAME =====")
    print()

def display_menu1():
    print("1. New Game")
    print("2. Continue")
    print("3. Quit Game")

def display_menu2():
    print("1. Explore Next Room")
    print("2. View Inventory")
    print("3. Use Healing Potion")
    print("4. Save Game")
    print("5. Quit Game")

def display_player(player):
    print(f"Player: {player[0]}")
    print(f"Health: {player[1]}")
    print(f"Gold: {player[2]}")
    print(f"Rooms Explored: {player[3]} / 10")

def save_player(player):
    with open("dungeon_save.dat", "wb") as file:
        pickle.dump(player, file)
    print("Your game has been saved.")

def load_player():
    with open("dungeon_save.dat", "rb") as file:
        player = pickle.load(file)
        return player

def run_game(player):
    while True:
        display_menu2()
        command = input("\nEnter your choice: ")
        if command == "1":
            #explore next room
            pass
        elif command == "2":
            #view player inventory
            pass
        elif command == "3":
            #use a healing potion if one found in inventory, error if none in inventory
            pass
        elif command == "4":
            #save game
            save_player(player)
            pass
        elif command == "5":
            print("Thanks for playing!")
            sys.exit()
        else:
            print("Invalid command. Please try again.")

def init_player():
    player = []
    #establish player starting values
    name = input("Player Name: ")
    hp = 100
    gold = 0
    room = 0
    inventory = []
    player.append(name)
    player.append(hp)
    player.append(gold)
    player.append(room)
    player.append(inventory)
    return player

def explore_next_room(player):
    pass

def view_inventory(player):
    if len(player[4]) < 1:
        print("Your inventory is empty.") 
        print("Keep exploring, maybe there is something useful around here...")
    else:
        print("===== Inventory =====")
        for i, item in player[4]:
            print(f"{i}. {item}")
        print(f"Total Items: {len(player[4])}")

def heal_encounter(player):
    pass

def use_potion(player):
    pass

def monster_encounter(player):
    pass

def treasure_encounter(player):
    pass

def empty_room(player):
    pass