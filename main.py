import time
import random
from AsciiArt import Relaxing_View
Mansion = {
    "Diner": ["Living Room", "Camera Room 1", "Record Room"],
    "Living Room": ["Diner", "Stage", "Bathroom 1"],
    "Bathroom 1": ["Living Room"],
    "Stage": ["Living Room", "Camera Room 2", "Patio", "Basement Entrance"],
    "Patio": ["Stage", "Closet", "Bathroom 2"],
    "Camera Room 1": ["Diner"],
    "Camera Room 2": ["Stage"],
    "Camera Room 3": ["Kitchen"],
    "Closet": ["Patio"],
    "Basement Entrance": ["Stage", "Basement 1"],
    "Basement 1": ["Basement Entrance", "Basement 2"],
    "Basement 2": ["Basement 1", "Record Room"],
    "Record Room": ["Basement 2", "Diner", "Kitchen"],
    "Kitchen": ["Record Room", "Camera Room 3", "Bathroom 2", "Wine Cellar"],
    "Bathroom 2": ["Kitchen", "Patio"],
    "Wine Cellar": ["Kitchen"]
}
The_Gang = {
    "Eric": "Stage",
    "Jessica": "Nowhere",
    "Edgar": "Nowhere",
    "Michael": "Nowhere",
    "Alan": "Nowhere",
    "EricPath": 2,
    "JessicaPath": 1,
    "EdgarPath": 1,
    "MichaelPath": 2,
    "AlanPath": 1,
    "Invisble": False,
    "Lock1": False,
    "Lock2": False,
    "EricLastRoom": "Stage",
    "JessicaLastRoom": "Stage",
    "EdgarLastRoom": "Stage",
    "MichaelLastRoom": "Wine Cellar",
    "AlanLastRoom": "Stage"
}
Player = dict({
    "Previous Room": "Record Room",
    "Room": "Record Room",
    "Time": 0.0,
    "ShowTime": 12,
    "Power": 100,
    "Night": 1,
    "Difficulty": 0,
    "Memory": ["Dad! Pass me the ball! Oh lunch is ready? Coming!", "You remember a relaxing view of the sunset. Trees, grass, hills, a light orange sky, ahh... good ole 5:40pm.", "You have homework to do!", "Hey Alan! How has your day been?", "Are we going on a trip today?", "I feel exhausted.", "Stop playing with your toys, it's bed time", "Goodnight Alan", "Hey Alan are you moving?"]
})
def slow_print(word, delay):
    print(word)
    time.sleep(delay)
def Lock_Doors():
    print("Do you want too lock/unlock doors? (1) Yes (2) No")
    LockChoice = input(">")
    if LockChoice == "1":
        while True:
            print("""
                Which door do you want to lock? (If it's already locked, select it again to unlock it) (Door Closing takes 5 power per turn)
                (1) Stage - Living Room 
                (2) Diner - Record Room""")
            LockChoice = input(">")
            if LockChoice == "1":
                if The_Gang["Lock1"] == False:
                    The_Gang["Lock1"] = True
                else:
                    The_Gang["Lock1"] = False
                break
            if LockChoice == "2":
                if The_Gang["Lock2"] == False:
                    The_Gang["Lock2"] = True
                else:
                    The_Gang["Lock2"] = False
                break
            else:
                print("You decided not to lock or unlock anything...")
                break



def Cancel_Movement():
    if The_Gang["Lock1"] == True:
        if (The_Gang["EdgarLastRoom"] == "Stage" and The_Gang["Edgar"] == "Living Room") or (The_Gang["EdgarLastRoom"] == "Living Room" and The_Gang["Edgar"] == "Stage"):
            The_Gang["Edgar"] = The_Gang["EdgarLastRoom"]
            if The_Gang["EdgarPath"] == 1:
                The_Gang["EdgarPath"] = 2
            elif The_Gang["EdgarPath"] == 2:
                The_Gang["EdgarPath"] = 3
            elif The_Gang["EdgarPath"] == 3:
                The_Gang["EdgarPath"] = 1
            print("ARGGGGGGGGGGGGGGGGGGGGGH")
            print("You heard some screaming far off... perhaps a monster bumped to a door")
        if (The_Gang["JessicaLastRoom"] == "Stage" and The_Gang["Jessica"] == "Living Room") or (The_Gang["JessicaLastRoom"] == "Living Room" and The_Gang["Jessica"] == "Stage"):
            The_Gang["Jessica"] = The_Gang["JessicaLastRoom"]
            if The_Gang["JessicaPath"] == 1:
                The_Gang["JessicaPath"] = 2
            elif The_Gang["JessicaPath"] == 2:
                The_Gang["JessicaPath"] = 3
            elif The_Gang["JessicaPath"] == 3:
                The_Gang["JessicaPath"] = 1
            print("ARGGGGGGGGGGGGGGGGGGGGGH")
            print("You heard some screaming far off... perhaps a monster bumped to a door")
        if (The_Gang["EdgarLastRoom"] == "Stage" and The_Gang["Edgar"] == "Living Room") or (The_Gang["EdgarLastRoom"] == "Living Room" and The_Gang["Edgar"] == "Stage"):
            The_Gang["Edgar"] = The_Gang["EdgarLastRoom"]
            if The_Gang["EdgarPath"] == 1:
                The_Gang["EdgarPath"] = 2
            elif The_Gang["EdgarPath"] == 2:
                The_Gang["EdgarPath"] = 3
            elif The_Gang["EdgarPath"] == 3:
                The_Gang["EdgarPath"] = 1
            print("ARGGGGGGGGGGGGGGGGGGGGGH")
            print("You heard some screaming far off... perhaps a monster bumped to a door")
        if (The_Gang["MichaelLastRoom"] == "Stage" and The_Gang["Michael"] == "Living Room") or (The_Gang["MichaelLastRoom"] == "Living Room" and The_Gang["Michael"] == "Stage"):
            The_Gang["Michael"] = The_Gang["MichaelLastRoom"]
            if The_Gang["MichaelPath"] == 1:
                The_Gang["MichaelPath"] = 2
            elif The_Gang["MichaelPath"] == 2:
                The_Gang["MichaelPath"] = 3
            elif The_Gang["MichaelPath"] == 3:
                The_Gang["MichaelPath"] = 1
            print("ARGGGGGGGGGGGGGGGGGGGGGH")
            print("You heard some screaming far off... perhaps a monster bumped to a door")
        if (The_Gang["AlanLastRoom"] == "Stage" and The_Gang["Alan"] == "Living Room") or (The_Gang["AlanLastRoom"] == "Living Room" and The_Gang["Alan"] == "Stage"):
            The_Gang["Alan"] = The_Gang["AlanLastRoom"]
            if The_Gang["AlanPath"] == 1:
                The_Gang["AlanPath"] = 2
            elif The_Gang["AlanPath"] == 2:
                The_Gang["AlanPath"] = 3
            elif The_Gang["AlanPath"] == 3:
                The_Gang["AlanPath"] = 1
            print("ARGGGGGGGGGGGGGGGGGGGGGH")
            print("You heard some screaming far off... perhaps a monster bumped to a door")
    if The_Gang["Lock2"] == True:
        if (The_Gang["EdgarLastRoom"] == "Diner" and The_Gang["Edgar"] == "Record Room") or (The_Gang["EdgarLastRoom"] == "Record Room" and The_Gang["Edgar"] == "Diner"):
            The_Gang["Edgar"] = The_Gang["EdgarLastRoom"]
            if The_Gang["EdgarPath"] == 1:
                The_Gang["EdgarPath"] = 2
            elif The_Gang["EdgarPath"] == 2:
                The_Gang["EdgarPath"] = 3
            elif The_Gang["EdgarPath"] == 3:
                The_Gang["EdgarPath"] = 1
            print("ARGGGGGGGGGGGGGGGGGGGGGH")
            print("You heard some screaming far off... perhaps a monster bumped to a door")
        if (The_Gang["JessicaLastRoom"] == "Diner" and The_Gang["Jessica"] == "Record Room") or (The_Gang["JessicaLastRoom"] == "Record Room" and The_Gang["Jessica"] == "Diner"):
            The_Gang["Jessica"] = The_Gang["JessicaLastRoom"]
            if The_Gang["JessicaPath"] == 1:
                The_Gang["JessicaPath"] = 2
            elif The_Gang["JessicaPath"] == 2:
                The_Gang["JessicaPath"] = 3
            elif The_Gang["JessicaPath"] == 3:
                The_Gang["JessicaPath"] = 1
            print("ARGGGGGGGGGGGGGGGGGGGGGH")
            print("You heard some screaming far off... perhaps a monster bumped to a door")
        if (The_Gang["EdgarLastRoom"] == "Diner" and The_Gang["Edgar"] == "Record Room") or (The_Gang["EdgarLastRoom"] == "Record Room" and The_Gang["Edgar"] == "Diner"):
            The_Gang["Edgar"] = The_Gang["EdgarLastRoom"]
            if The_Gang["EdgarPath"] == 1:
                The_Gang["EdgarPath"] = 2
            elif The_Gang["EdgarPath"] == 2:
                The_Gang["EdgarPath"] = 3
            elif The_Gang["EdgarPath"] == 3:
                The_Gang["EdgarPath"] = 1
            print("ARGGGGGGGGGGGGGGGGGGGGGH")
            print("You heard some screaming far off... perhaps a monster bumped to a door")
        if (The_Gang["MichaelLastRoom"] == "Diner" and The_Gang["Michael"] == "Record Room") or (The_Gang["MichaelLastRoom"] == "Record Room" and The_Gang["Michael"] == "Diner"):
            The_Gang["Michael"] = The_Gang["MichaelLastRoom"]
            if The_Gang["MichaelPath"] == 1:
                The_Gang["MichaelPath"] = 2
            elif The_Gang["MichaelPath"] == 2:
                The_Gang["MichaelPath"] = 3
            elif The_Gang["MichaelPath"] == 3:
                The_Gang["MichaelPath"] = 1
            print("ARGGGGGGGGGGGGGGGGGGGGGH")
            print("You heard some screaming far off... perhaps a monster bumped to a door")
        if (The_Gang["AlanLastRoom"] == "Diner" and The_Gang["Alan"] == "Record Room") or (The_Gang["AlanLastRoom"] == "Record Room" and The_Gang["Alan"] == "Diner"):
            The_Gang["Alan"] = The_Gang["AlanLastRoom"]
            if The_Gang["AlanPath"] == 1:
                The_Gang["AlanPath"] = 2
            elif The_Gang["AlanPath"] == 2:
                The_Gang["AlanPath"] = 3
            elif The_Gang["AlanPath"] == 3:
                The_Gang["AlanPath"] = 1
            print("ARGGGGGGGGGGGGGGGGGGGGGH")
            print("You heard some screaming far off... perhaps a monster bumped to a door")








def Camera():
    if Player["Power"] > 0:
        RoomOptions = ["Diner", "Living Room", "Stage", "Patio", "Record Room", "Kitchen", "Wine Cellar"]
        print("Do you want to check the security cameras? (Cost: 1.5 Power for 3 Checks) (1) Yes (2) No")
        CameraChoice = input(">")
        if CameraChoice == "1":
            for i in range(3):
                print("""
                        (1) Diner
                        (2) Living Room
                        (3) Stage
                        (4) Patio
                        (5) Record Room
                        (6) Kitchen
                        (7) Wine Cellar""")
                try:
                    CameraSelection = int(input(">"))
                    print("""
                                               Camera
                            #############################################
                             ===========================================
                            #############################################
                            """)
                    if The_Gang["Eric"] == RoomOptions[CameraSelection - 1]:
                        print("Eric")
                    if The_Gang["Jessica"] == RoomOptions[CameraSelection - 1]:
                        print("Jessica")
                    if The_Gang["Edgar"] == RoomOptions[CameraSelection - 1]:
                        if The_Gang["Invisble"] != True:
                            print("Edgar")
                    if The_Gang["Michael"] == RoomOptions[CameraSelection - 1]:
                        print("Michael")
                    if The_Gang["Alan"] == RoomOptions[CameraSelection - 1]:
                        print("Alan")
                    print("""
                            #############################################
                             ===========================================
                            #############################################
                            """)
                except ValueError:
                    print("You click a button, nothing happened... you still lost 0.5 power though.")
                Player["Power"] -= 0.5
    else:
        print("You try to click buttons, but nothing turns on, maybe cause the power is 0%")


def Monsters_Move():
    The_Gang["EricLastRoom"] = The_Gang["Eric"]
    The_Gang["JessicaLastRoom"] = The_Gang["Jessica"]
    The_Gang["EdgarLastRoom"] = The_Gang["Edgar"]
    The_Gang["MichaelLastRoom"] = The_Gang["Michael"]
    The_Gang["AlanLastRoom"] = The_Gang["Alan"]
    EricRoom = Mansion[The_Gang["Eric"]]
    EricChoice = random.randint(1, 3)
    JessicaChoice = random.randint(1, random.randint(1, random.randint(1, 4)))
    EdgarChoice = random.randint(1, 6)


    MichaelChoice = random.randint(1, 2)
    if EricChoice == 1:
        if The_Gang["EricPath"] == 1:
            if len(EricRoom) > 1:
                EricRoomChoice = EricRoom[1]
                The_Gang["Eric"] = EricRoomChoice
            else:
                The_Gang["EricPath"] = 2
        elif The_Gang["EricPath"] == 2:
            if len(EricRoom) > 1:
                EricRoomChoice = EricRoom[0]
                The_Gang["Eric"] = EricRoomChoice
            else:
                The_Gang["EricPath"] = 3
        elif The_Gang["EricPath"] == 3:
            Stay = random.randint(1, 3)
            if Stay != 1:
                if len(EricRoom) <= 2:
                    EricRoomChoice = EricRoom[random.randint(0, len(EricRoom) - 1)]
                    The_Gang["Eric"] = EricRoomChoice
                else:
                    if len(EricRoom) > 3:
                        EricRoomChoice = EricRoom[random.randint(2, len(EricRoom) - 1)]
                        The_Gang["Eric"] = EricRoomChoice
                    else:
                        EricRoomChoice = EricRoom[random.randint(1, len(EricRoom) - 1)]
                        The_Gang["Eric"] = EricRoomChoice


            else:
                The_Gang["EricPath"] = 1
    if Player["Night"] >= 2:
        if JessicaChoice == 1:
            for i in range(2):
                JessicaRoom = Mansion[The_Gang["Jessica"]]
                if The_Gang["JessicaPath"] == 1:
                    if len(JessicaRoom) > 1:
                        JessicaRoomChoice = JessicaRoom[1]
                        The_Gang["Jessica"] = JessicaRoomChoice
                    else:
                        The_Gang["JessicaPath"] = 2
                elif The_Gang["JessicaPath"] == 2:
                    if len(JessicaRoom) > 1:
                        JessicaRoomChoice = JessicaRoom[0]
                        The_Gang["Jessica"] = JessicaRoomChoice
                    else:
                        The_Gang["JessicaPath"] = 3
                elif The_Gang["JessicaPath"] == 3:
                    Stay = random.randint(1, 10)
                    if Stay != 1:
                        JessicaRoomChoice = JessicaRoom[random.randint(0, len(JessicaRoom) - 1)]
                        The_Gang["Jessica"] = JessicaRoomChoice
                    else:
                        The_Gang["JessicaPath"] = 1
    if Player["Night"] >= 4:
        EdgarRoom = Mansion[The_Gang["Edgar"]]
        EdgarRoomChoice = The_Gang["Edgar"]
        if Player["Room"] not in EdgarRoom:
            if EdgarChoice == 1:
                The_Gang["Invisble"] = False
                if The_Gang["EdgarPath"] == 1:
                    if len(EdgarRoom) > 1:
                        EdgarRoomChoice = EdgarRoom[1]

                    else:
                        The_Gang["EdgarPath"] = 2
                elif The_Gang["EdgarPath"] == 2:
                    if len(EdgarRoom) > 1:
                        EdgarRoomChoice = EdgarRoom[0]

                    else:
                        The_Gang["EdgarPath"] = 3
                elif The_Gang["EdgarPath"] == 3:
                    Stay = random.randint(1, 2)
                    if Stay != 1:
                        EdgarRoomChoice = EdgarRoom[random.randint(0, len(EdgarRoom) - 1)]

                    else:
                        The_Gang["EdgarPath"] = 1
            else:
                The_Gang["Invisble"] = True



        else:
            EdgarRoomChoice = Player["Room"]
            The_Gang["Invisble"] = False
        The_Gang["Edgar"] = EdgarRoomChoice


    if Player["Night"] >= 5:
        MichaelRoom = Mansion[The_Gang["Michael"]]
        if MichaelChoice == 1:
            if The_Gang["MichaelPath"] == 1:
                if len(MichaelRoom) > 1:
                    MichaelRoomChoice = MichaelRoom[1]
                    The_Gang["Michael"] = MichaelRoomChoice
                else:
                    The_Gang["MichaelPath"] = 2
            elif The_Gang["MichaelPath"] == 2:
                if len(MichaelRoom) > 1:
                    MichaelRoomChoice = MichaelRoom[0]
                    The_Gang["Michael"] = MichaelRoomChoice
                else:
                    The_Gang["MichaelPath"] = 3
            elif The_Gang["MichaelPath"] == 3:
                Stay = random.randint(1, 2)
                if Stay != 1:
                    if len(MichaelRoom) <= 2:
                        MichaelRoomChoice = MichaelRoom[random.randint(0, len(MichaelRoom) - 1)]
                        The_Gang["Michael"] = MichaelRoomChoice
                    else:
                        if len(MichaelRoom) > 3:
                            MichaelRoomChoice = MichaelRoom[random.randint(2, len(MichaelRoom) - 1)]
                            The_Gang["Michael"] = MichaelRoomChoice
                        else:
                            MichaelRoomChoice = MichaelRoom[random.randint(1, len(MichaelRoom) - 1)]
                            The_Gang["Michael"] = MichaelRoomChoice
                else:
                    The_Gang["MichaelPath"] = random.randint(1, 3)
    if Player["Night"] > 6:
        AlanRoom = Mansion[The_Gang["Alan"]]
        AlanRoomChoice = The_Gang["Alan"]
        if Player["Room"] not in AlanRoom:
            if Player["Previous Room"] not in AlanRoom:
                if The_Gang["AlanPath"] == 1:
                    if len(AlanRoom) > 1:
                        AlanRoomChoice = AlanRoom[1]
                    else:
                        The_Gang["AlanPath"] = 2
                elif The_Gang["AlanPath"] == 2:
                    if len(AlanRoom) > 1:
                        AlanRoomChoice = AlanRoom[0]

                    else:
                        The_Gang["AlanPath"] = 3
                elif The_Gang["AlanPath"] == 3:
                    Stay = random.randint(1, 4)
                    if Stay != 1:
                        if len(AlanRoom) <= 2:
                            AlanRoomChoice = AlanRoom[random.randint(0, len(AlanRoom) - 1)]

                        else:
                            if len(AlanRoom) > 3:
                                AlanRoomChoice = AlanRoom[random.randint(2, len(AlanRoom) - 1)]

                            else:
                                AlanRoomChoice = AlanRoom[random.randint(1, len(AlanRoom) - 1)]




                    else:
                        The_Gang["AlanPath"] = 1


            else:
                AlanRoomChoice = Player["Previous Room"]



        else:
            AlanRoomChoice = Player["Room"]
        The_Gang["Alan"] = AlanRoomChoice



def Special_Room():
    if Player["Room"] == "Camera Room 1" or Player["Room"] == "Camera Room 2" or Player["Room"] == "Camera Room 3":
        Camera()
        Lock_Doors()
    elif Player["Room"] == "Patio":
        print(Relaxing_View)
def Moving_Rooms():
    while True:
        try:
            Count = 0
            current_rooms = Mansion[Player["Room"]]
            if Player["Power"] > 0:
                for i in Mansion[Player["Room"]]:
                    Count += 1
                    print(f"{Count}. {i}")
            else:
                for i in Mansion[Player["Room"]]:
                    Count += 1
                    print(f"{Count}. ???")

            if Player["Power"] > 0:
                print("Monster Radar:")
                for i in current_rooms:
                    if The_Gang["Eric"] == i:
                        print(f"{i}: Eric")
                    if The_Gang["Jessica"] == i:
                        print(f"{i}: Jessica")
                    if The_Gang["Edgar"] == i:
                        print(f"{i}: Edgar")
                    if The_Gang["Michael"] == i:
                        print(f"{i}: Michael")
                    if The_Gang["Alan"] == i:
                        print(f"{i}: Alan")
            else:
                print("Monster Radar???")

            print("Which room would you like to go? (0 to stay)")
            Room_Choice = int(input(">"))
            if Room_Choice != 0:
                if Room_Choice > 0 and Room_Choice <= len(current_rooms):
                    Player["Room"] = current_rooms[Room_Choice - 1]
                    break
                else:
                    print("...")
            else:
                break

        except ValueError:
            print("...")








def Current_Status():
    if Player["Power"] > 0:
        print(f"""
        =========================================================
        ############## Alan's Security Note Pad #################
        =========================================================

                Position: {Player["Room"]}
                Hour: {Player["ShowTime"]}
                Power: {Player["Power"]}
                Night: {Player["Night"]}
                Controls: 1, 2, 3, 4, 5, esc for room movement/camera choice.
                {random.choice(Player["Memory"])}
                


                    """)
        Moving_Rooms()
        print("""
        =========================================================
        ##################### Tm 1986 ###########################
        =========================================================""")
    else:
        print(f"""
                =========================================================
                ############## Alan's Security Note Pad #################
                =========================================================

                        Position: ???
                        Hour: ???
                        Power: 0%
                        Night: {Player["Night"]}
                        Controls: 1, 2, 3, 4, 5, esc for room movement/camera choice.
                        {random.choice(Player["Memory"])}



                            """)
        Moving_Rooms()
        print("""
                =========================================================
                ##################### Tm 1986 ###########################
                =========================================================""")



Alive = True
print("Do you want to skip the intro? (1) Yes (2) No")
SkipCutscene = input(">")
if SkipCutscene == "2":
    slow_print("Ok, so your uncle and aunt left this mansion to our inheretance, we don't want it. It's dirt old", 5)
    slow_print("So we are paying you to keep it managed, the contract said that the animatronics must live in the place, with comfort, weird", 6)
    slow_print("Be careful, we don't know why they died, nor why they're child also did.", 4)


while Alive:
    Player["Previous Room"] = Player["Room"] # type: ignore
    Current_Status()
    Player["Power"] -= 0.1
    Special_Room()
    Monsters_Move()
    Cancel_Movement()
    if Player["Time"] < 1 :
        Player["ShowTime"] = 12
    elif Player["Time"] < 2.0:
        Player["ShowTime"] = 1
    elif Player["Time"] < 3.0:
        Player["ShowTime"] = 2
    elif Player["Time"] < 4.0:
        Player["ShowTime"] = 3
    elif Player["Time"] < 5.0:
        Player["ShowTime"] = 4
    elif Player["Time"] < 6.0:
        Player["ShowTime"] = 5
    elif Player["Time"] < 7.0:
        Player["ShowTime"] = 6
    if The_Gang["Lock1"] == True:
        Player["Power"] -= 5
    if The_Gang["Lock2"] == True:
        Player["Power"] -= 5
    for i in ["Eric", "Jessica", "Edgar", "Michael", "Alan"]:
        if Player["Room"] == The_Gang[i]:

            slow_print("CRACK", 3)
            slow_print("ARGGGGGGHH", 1)
            slow_print(f"You've been terminated by {i}!", 5)
            Alive = False
    Player["Time"] += 0.1
    if Player["Time"] > 6:
        if Player["Night"] != 7:
            slow_print("Night Finished! Next Night...", 5)
            Player["Room"] = "Record Room"
            Player["Time"] = 0.0
            Player["Night"] += 1
            Player["Difficulty"] += 1
            Player["Power"] = (100 - Player["Difficulty"])
            The_Gang["Eric"] = "Stage"
            if Player["Night"] > 1:
                The_Gang["Jessica"] = "Stage"
            if Player["Night"] > 3:
                The_Gang["Edgar"] = "Stage"
            if Player["Night"] > 4:
                The_Gang["Michael"] = "Wine Cellar"
            if Player["Night"] > 6:
                The_Gang["Alan"] = "Stage"

        else:
            print("You finished your work week! Have your payday of 15$ Come back tommorow at 12:00!")
            Alive = False # You are still alive this is just an overglorified Game variable




