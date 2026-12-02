import dungeon as d
import pickle
import os
import sys

def main():
    d.display_title()
    d.display_menu1()
    while True:
        command = input("\nEnter your choice: ")
        if command == "1":
            #initialize player, load inventory list,  start game
            print(f"\n===== NEW GAME =====")
            player = d.init_player()
            d.save_player(player)
            print()
            d.display_title()
            d.display_player(player)
            print()
            #command menu, play game
            d.run_game(player)
        elif command == "2":
            #check for game file
            if os.path.isfile("dungeon_save.dat"):
                #if player data found:
                player = d.load_player()
                d.display_title()
                d.display_player(player)
                print()
                #command menu, play game
                d.run_game(player)
            #if no player data found:
            else:
                #error message, back to menu
                print("Save data not found.\nBack to main menu.")
                continue
        elif command == "3":
            break
        else:
            print("Invalid command. Please try again.")
    print("\nThanks for playing!")

if __name__ == "__main__":
    main()