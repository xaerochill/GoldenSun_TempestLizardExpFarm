# GoldenSun_TempestLizardExpFarm
Script to farm Tempest Lizard in Golden Sun up to level up to 40 to get the RetroAchievement

Not tested with speed-up

# Video of usage:
https://youtu.be/tFoXlyN5MXU

# Technical notes:
 1. Run in your Python IDE of choice (so you can stop the commands if it fails), then quickly Alt-Tab to the emulator
    * Status updates will be provided in the IDE's console- useful for seeing if wait-times are wrong
 2. Requires pydirectinput library to feed into DirectX applications
    * Other (older) windows keystroke methods will not work
       * (e.g. keybd_event functionality does not work)

# Game-state requirements/caveats:
 1. The savefile must be in slot 1
    * Saved on World Map at Crossbone Isle
      * Saved just below the Tornado with the Tempest Lizard
 2. Party order default: Isaac Garett Ivan Mia
 3. Mia knows Douse as her *last* psynergy in the menu
 4. Probably need to have all Djinn (7 each element)(Not Tested)
 5. All djinn assigned to their primary element user (e.g. Earth->Isaac)
 6. Must have inventory space for a stack of potions for all fighters

# Gameplay notes:
 1. If your entire team levels up at once (unlikely), the wait time after the fight but before Djinn reset may not be long enough
    * (Increase time.sleep(15) at the end of turn 3, or do that one manually)
 2. No point in selling excess potions, you should hit the gold cap (999,999 Coins) before level 40
 3. Number of kills required (example):
    * Assuming Isaac is strong enough to kill with Flint: 1,768 Exp per kill (30% bonus w/ Venus Djinn kill- 1,360 base exp)
    * Exp reqs:
       * Source: https://gamefaqs.gamespot.com/gba/468548-golden-sun/faqs/18175
    * Start:Isaac lvl 25 exp:  60,893
    * End:  Isaac lvl 40 exp: 418,674
    * (lvl40-lvl25)/ExpPerKill= KillsTo_lvl40
    * (418,674-60,893)/1,768 ~= 203 kills required

# This took me ~7 hours of game time
