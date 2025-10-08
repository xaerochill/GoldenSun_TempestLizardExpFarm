"""
Created on Oct 7, 2025

Script to farm Tempest Lizard in Golden Sun
To level up to 40 to get the RetroAchievement
Not tested with speed-up

Technical notes:
Requires pydirectinput library to feed into DirectX applications
 Other (older) windows keystroke methods will not work
  (e.g. keybd_event functionality does not work)
Run in your Python IDE of choice, then quickly Alt-Tab to the emulator
 Status updates will be provided in the IDE's console
  Useful for seeing if wait-times are wrong

Game-state requirements/caveats:
The savefile must be in slot 1
 Saved on World Map at Crossbone Isle
  Saved just below the Tornado with the Tempest Lizard
Party order default: Isaac Garett Ivan Mia
Mia knows Douse as her *last* psynergy in the menu
Probably need to have all Djinn (7 each element)(Not Tested)
All djinn assigned to their primary element user (e.g. Earth->Isaac)
Must have inventory space for a stack of potions for all fighters

Gameplay notes:
If your entire team levels up at once (unlikely), the wait time
 after the fight but before Djinn reset may not be long enough
  (Inc. time.sleep(15) at the end of turn 3, or do that one manually)
No point in selling excess potions, you should hit the gold cap
 (999,999 Coins) before level 40
Number of kills required (example):
 Assuming Isaac is strong enough to kill with Flint
  1,768 Exp per kill (30% bonus w/ Venus Djinn kill- 1,360 base exp)
 Exp reqs:
  Source: https://gamefaqs.gamespot.com/gba/468548-golden-sun/faqs/18175
  Start:Isaac lvl 25 exp:  60,893
  End:  Isaac lvl 40 exp: 418,674
 (lvl40-lvl25)/ExpPerKill= KillsTo_lvl40
 (418,674-60,893)/1,768 ~= 203 kills required
 This took me ~7 hours of game time

@author: Levers of Giants
"""
#--------------------Inputs---------------------
NumFights = 2 # Number of Fights to run
AltTabTime = 1 # Seconds
#--------------------Controls-------------------
# If you remapped your keys, you'll need to change this
Akey = 'x'
Bkey = 'z'
Selectkey = 'w'
Startkey = 'enter'
Resetkey = 'h'
# Leftkey= Left Arrow Key, etc.
Rightkey = 'right'
Leftkey = 'left'
Upkey = 'up'
Downkey = 'down'
#-----------------------------------------------
import time,pydirectinput
# Gives you x seconds to Alt-Tab into the emulator
time.sleep(AltTabTime)
#--------------------Tests----------------------
# Can uncomment these, run, and Alt-Tab into Notepad to test outputs
# pydirectinput.press(Akey)
# pydirectinput.keyDown(Akey)
# time.sleep(1)
# pydirectinput.keyUp(Akey)

# ***Start Tempest Lizard Farm Script***
#----------Subroutines for Single Loop----------
def LoadSaveFile():
    # Sleep times allow for loading
    pydirectinput.press(Akey);time.sleep(2.3)
    pydirectinput.press(Akey);time.sleep(0.2)
    pydirectinput.press(Akey);time.sleep(2)
def Douse():
    # menu -> psynergy
    pydirectinput.press(Akey);time.sleep(0.2)
    pydirectinput.press(Akey);time.sleep(0.2)
    # Select Mia
    pydirectinput.press(Leftkey)
    pydirectinput.press(Akey)
    # Use Douse
    pydirectinput.press(Leftkey) # More robust that right
    pydirectinput.press(Upkey) # Douse should be last in list
    pydirectinput.press(Akey);time.sleep(7)
def Turn1():
    # Select Djinn Menu
    pydirectinput.press(Akey)
    pydirectinput.press(Akey)
    pydirectinput.press(Rightkey)
    pydirectinput.press(Rightkey)
    pydirectinput.press(Akey)
    # Isaac uses Bane
    pydirectinput.press(Rightkey)
    pydirectinput.press(Downkey)
    pydirectinput.press(Akey)
    pydirectinput.press(Akey)
    # Garett uses Flash
    pydirectinput.press(Rightkey)
    pydirectinput.press(Rightkey)
    pydirectinput.press(Akey)    
    pydirectinput.press(Rightkey)
    pydirectinput.press(Akey)    
    pydirectinput.press(Akey)    
    # Other 2 Defend
    pydirectinput.press(Leftkey)
    pydirectinput.press(Akey)
    pydirectinput.press(Leftkey)
    pydirectinput.press(Akey)
    pydirectinput.press(Leftkey)
    pydirectinput.press(Akey)
    # Hold "A" until the animations are done
    pydirectinput.keyDown(Akey)
    time.sleep(16)
    pydirectinput.keyUp(Akey)
def Turn2():
    # Select Djinn Menu
    pydirectinput.press(Akey)
    pydirectinput.press(Rightkey)
    pydirectinput.press(Rightkey)
    pydirectinput.press(Akey)
    # Isaac uses Granite
    pydirectinput.press(Downkey)
    pydirectinput.press(Akey)
    pydirectinput.press(Akey)
    # Other 2 Defend
    pydirectinput.press(Leftkey)
    pydirectinput.press(Akey)
    pydirectinput.press(Leftkey)
    pydirectinput.press(Akey)
    # Mia uses Spritz
    pydirectinput.press(Rightkey)
    pydirectinput.press(Rightkey)
    pydirectinput.press(Akey)
    pydirectinput.press(Upkey)
    pydirectinput.press(Upkey)
    pydirectinput.press(Akey)
    pydirectinput.press(Akey)
    # Hold "A" until the animations are done
    pydirectinput.keyDown(Akey)
    time.sleep(19)
    pydirectinput.keyUp(Akey)
def Turn3():
    # Select Djinn Menu
    pydirectinput.press(Akey)
    pydirectinput.press(Rightkey)
    pydirectinput.press(Rightkey)
    pydirectinput.press(Akey)
    # Isaac uses Flint
    pydirectinput.press(Akey)
    pydirectinput.press(Akey)
    # Other 3 Defend
    pydirectinput.press(Leftkey)
    pydirectinput.press(Akey)
    pydirectinput.press(Leftkey)
    pydirectinput.press(Akey)
    pydirectinput.press(Leftkey)
    pydirectinput.press(Akey)
    # Hold "A" until the animations are done
    pydirectinput.keyDown(Akey)
    time.sleep(15)
    pydirectinput.keyUp(Akey)
    # Press "B" twice in case inventory is full of potions
    pydirectinput.press(Bkey);time.sleep(0.5)
    pydirectinput.press(Bkey)
def ResetDjinn():
    pydirectinput.press(Akey)
    pydirectinput.press(Rightkey)
    pydirectinput.press(Akey)
    pydirectinput.press(Selectkey) # Flint
    pydirectinput.press(Downkey)
    pydirectinput.press(Selectkey) # Granite
    pydirectinput.press(Upkey)
    pydirectinput.press(Upkey)
    pydirectinput.press(Selectkey) # Bane
    pydirectinput.press(Rightkey)
    pydirectinput.press(Upkey)
    pydirectinput.press(Selectkey) # Flash
    pydirectinput.press(Downkey)
    pydirectinput.press(Leftkey)
    pydirectinput.press(Leftkey)
    pydirectinput.press(Upkey)
    pydirectinput.press(Upkey)
    pydirectinput.press(Upkey)
    pydirectinput.press(Selectkey) # Spritz
    pydirectinput.press(Bkey)
    pydirectinput.press(Bkey)
def MoveToInterior():
    pydirectinput.keyDown(Bkey)
    pydirectinput.keyDown(Downkey)
    time.sleep(2)
    pydirectinput.keyDown(Rightkey)
    time.sleep(2.5)
    pydirectinput.keyUp(Downkey)
    pydirectinput.keyDown(Upkey)
    time.sleep(1.5)
    pydirectinput.keyUp(Rightkey)
    time.sleep(0.5)
    pydirectinput.keyUp(Upkey)
    pydirectinput.keyUp(Bkey)
    time.sleep(1)
def MoveToTornado():
    pydirectinput.keyDown(Bkey)
    pydirectinput.keyDown(Downkey)
    time.sleep(0.5)
    pydirectinput.keyDown(Leftkey)
    time.sleep(1.25)
    pydirectinput.keyUp(Downkey)
    pydirectinput.keyDown(Upkey)
    time.sleep(3)
    pydirectinput.keyUp(Leftkey)
    time.sleep(1.5)
    pydirectinput.keyUp(Upkey)
    pydirectinput.keyUp(Bkey)
def SaveGame():
    pydirectinput.press(Startkey)
    pydirectinput.press(Akey);time.sleep(0.2)
    pydirectinput.press(Akey);time.sleep(0.5)
    pydirectinput.press(Leftkey)
    pydirectinput.press(Akey);time.sleep(3)
    pydirectinput.press(Akey)
#-----------------One Fight---------------------
def SingleFight():
    print("Loading Save File")
    LoadSaveFile()
    # Walk up to tornado
    pydirectinput.keyDown(Upkey);time.sleep(0.5)
    pydirectinput.keyUp(Upkey);time.sleep(1)
    print("Using Douse")
    Douse()
    print("Turn 1 Begins")
    Turn1()
    print("Turn 2 Begins")
    Turn2()
    print("Turn 3 Begins")
    Turn3()
    print("Resetting Djinn")
    ResetDjinn()
    print("Moving to Interior")
    MoveToInterior()
    print("Moving to Tornado")
    MoveToTornado()
    print("Saving the Game")
    SaveGame()
#---------------Multiple Fights-----------------
def MultiFight(num):
    for i in range(0,num):
        print("Fight "+str(i))
        SingleFight()
        if i != num:
            pydirectinput.press(Resetkey)
            time.sleep(11)
#--------------------Run------------------------
MultiFight(NumFights)

