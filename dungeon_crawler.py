import dungeon as d

def main():
    d.display_title()
    d.display_menu1()
    while True:
        command = input("\nEnter your choice: ")
        if command == "1":
            #initialize player, load inventory list,  start game
            d.display_menu2()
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
                pass
            elif command == "5":
                break
        elif command == "2":
            #check for game file
            #if player data found:
                #command menu, play game
            #if no player data found:
                #error message, back to menu
            pass
        elif command == "3":
            break
        else:
            print("Invalid command. Please try again.")
    print("Thanks for playing!")

if __name__ == "__main__":
    main()