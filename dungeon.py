#module file for dungeon crawler project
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

def init_player():
    name = input("Player Name: ")
    hp = 100
    gold = 0
    room = 0
    return name, hp, gold, room