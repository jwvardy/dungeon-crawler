Project Overview:

For this project, I am developing a dungeon crawler game using Python.
The player will explore a dungeon containing 10 rooms. As the player explores, they may encounter monsters,
discover treasure, find healing potions, or enter empty rooms.

The objective is to survive all 10 rooms while collecting as much gold as possible.


============
INSTRUCTIONS
============


STARTING A GAME:
================
When you launch Dungeon Explorer, you will be presented with the following options:
    1. New Game: Start a new adventure.
    2. Load Game: Continue a previously saved adventure.
    3. Exit: Close the game.

To begin a new adventure:
    1. Select New Game.
    2. Enter your character's name when prompted.
    3. Your character will begin with:
     - 100 Health Points (HP).
     - 0 Gold.
     - 0 Rooms Explored.
     - An empty inventory.
    4. Once your character is created, the adventure begins!

LOADING YOUR GAME:
==================
To load your previous save data:
    - From the title menu, select 2. Continue
    - If a save file has been found, your player data will be restored and you may resume from where you left off.
    - If no save file is found, you will be sent back to the main menu to select new game.

MAIN MENU:
==========
During gameplay, the main menu displays your player's current stats and available actions.
    1. Explore Next Room
    2. View Inventory
    3. Use Healing Potion
    4. Save Game
    5. Exit Game

EXPLORING ROOMS:
----------------
The dungeon contains 10 rooms in total.
When the player selects 1. Explore Next Room, one of four random encounters will occur:
      ENCOUNTER      | CHANCE
    - Monster        : 40%
    - Treasure       : 30%
    - Healing Potion : 20%
    - Empty Room     : 10%
Exploring a new room increased the amount of rooms you have explored by 1.

MONSTER ENCOUNTERS:
-------------------
Player Damage is 8-15 (Choose a weapon? to do less or more/faster or slower)
When a Monster is encountered, here's what might come up:
    MONSTER   |  HP  |  DMG
    - Beast   : 20HP / 3-8DMG
    - Cyclops : 30HP / 5-10DMG
    - Phoenix : 40HP / 7-12DMG


When combat begins you will be given 2 options:
    1. Attack
    2. Run Away

When selecting 1. Attack:
    - Deal a random amount of damage between 8 and 15 to the monster.
    - If the monster survives the attack it will counter attack.
    - Monster attack damage is randomly determined each time it attacks.
    - Continue attacking the monster until one of you is defeated.
    - Defeating any monster awards the player with 10 gold.

When selecting 2. Run Away: 
    - Attempt to escape the monster encounter.
    - You have a 50% chance of escaping successfully.
    - If successful, combat ends immediately.
    - If unsuccessful, the monster attacks you and combat continues.
    - Successful escaping grants no gold.

NOTE: Keep an eye on your health during encounters to avoid dying. If you die, your adventure ends with you.


TREASURE ENCOUNTER:
-------------------
Treasure rooms contain valuable gold to collect.
When discovering treasure:
    - Receive a random amount of gold between 10 and 30.
    - The gold is automatically added to your player's existing balance.
    - The updated gold total will be displayed.

INVENTORY AND HEALING POTIONS:
------------------------------
Your inventory stores the items you collect during your dungeon crawl.
During this specific dungeon, you will only be able to pick up Healing Potions.

VIEW INVENTORY:
Select 2. View Inventory from the main menu to:
    - View all collected Healing Potions
    - See the number of Healing Potions currently collected.

USING HEALING POTIONS:
Select 3. Use Healing Potion from the main menu to:
    - The game will check if you have a Healing Potion available.
    - If you have one, Restore 25 HP to your current health total.
    - The Healing Potion is removed from your inventory, each potion only has 1 use.
    - You cannot have any more than 100 health.

SAVING YOUR ADVENTURE:
----------------------
Select 4. Save Game from the main menu to:
    - Save your character's current stats and information.
    - A confirmation will appear upon a successful save.
    - The game saves: 
        - Player Name
        - Current Health (HP)
        - Total Gold
        - Rooms Explored
        - Inventory Items

WINNING THE GAME:
=================
Achieve victory by exploring and surviving all 10 rooms in the dungeon.
The game will display a congratulatory message upon winning the game, displaying your:
    - Player's Name
    - Total Rooms Explored
    - Remaining Health
    - Total Gold Collected

LOSING THE GAME:
================
Upon reaching 0 player health during combat, your adventure will immediately come to an end.
A GAME OVER message will appear and display:
    - Player's Name
    - Total Rooms Explored
    - Remaining Health (0)
    - Total Gold Collected


========================================================
TIPS ON WINNING THE DUNGEON CRAWLER GAME **TOP SECRET**
========================================================
- Collecting Health Potions and saving them for situations where your health is low.
- Know your enemies, stronger monsters have more health and deal more damage.
    - Consider running away when your health is getting low.
- Save regularly. Protect your progress.