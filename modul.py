from msvcrt import getwch
from colors import Color
import os
import time

# 1. Gör ett valfritt program som suddar skärmen med os.system(‘cls’) vid flera tillfällen. Du kan även uppdatera ett gammalt program

# list = ["item1", "item2", "item3"]

# def write_list(list):
#     os.system("cls")
#     for i, name in enumerate(list, 1):
#         print(f"{i}. {name}")

# while True:
#     os.system("cls")
#     choice = input("Choose an alternative, 1 -Write list or 2 - Exit")
#     if choice == "1":
#         write_list(list)
#     elif choice == "2":
#         break
#     else:
#         continue

# 2. Använd sleep()-kommandot i valfritt projekt och spara som nytt filnamn sleep() används när du vill att programmet väntar innan det fortsätter
# import random
# from bcolors import bcolors


# running = True

# os.system("cls")
# print(bcolors.BOLD + bcolors.PURPLE + f"""    ===============================\n===== Welcome to guess the number =====\n    ===============================\n""")
# while running:
#     tries = 7
#     num = random.randint(1, 100)
#     print(bcolors.CYAN + f"Guess a number, 1-100, in 7 guesses\n")
#     while tries > 0:
#         while True:
#             guess = input(bcolors.DEFAULT + f"Guess {7-tries+1}/7, (q to exit): ")
#             if guess.lower() == "q":
#                 running = False
#                 break
#             try:
#                 guess = int(guess)
#                 break
#             except:
#                 print("You need to guess a number")
#                 continue
                
#         if running == False:
#             break
#         else:
#             if num > guess:
#                 time.sleep(1)
#                 print(bcolors.RED+ f"The number is larger\n")
#                 tries -= 1
#                 continue
#             elif num < guess:
#                 time.sleep(1)
#                 print(bcolors.BLUE+"The number is smaller\n")
#                 tries -=1
#                 continue
#             else:
#                 print(bcolors.GREEN + f"\n You got it right in {7-tries+1} guesses")
#                 break
        
    
#     print(bcolors.GREEN + f"\n----- The number was {num} -----")
#     if running:
#         while True:
#             run_again = input(bcolors.DEFAULT + f"\nDo you want to play again?, (y/ENTER): ")
#             if run_again.lower() == "y":
#                 os.system("cls")
#                 break
#             else:
#                 running = False
#                 break
#     else:
#         break
            
    
# 3. Gör ett välkomstprogram som väntar på en knapptryckning (utan ENTER) innan det avslutas getwch()

# keys = ["Q", ""]

# while True:
#     keys = getwch()
#     print(keys)
#     if keys == "\r":
#         print("You cannot press enter")
#     else:
#         "Welcome to the program!"
#         "Goodbye"
#         break

# 4. Gör en modul som ändrar färg (kolla projekt här på CR)


# print(Color.YELLOW + f"Hello")

# 5. Skapa ett färgstarkt program som använder färg samt något mer du lärt dig (se colors.txt nedan)

# colors_list = {
#     "RED" : Color.RED,
#     "ORANGE" : Color.ORANGE,
#     "YELLOW" : Color.YELLOW,
#     "GREEN" : Color.GREEN,
#     "BLUE" : Color.BLUE,
#     "INDIGO" : Color.INDIGO,
#     "VIOLET" : Color.VIOLET
# }

# def rainbow():
#     for name, color_code in colors_list.items():
#         print(color_code + f"{name}")
#         time.sleep(1)
# while True:
#     os.system("cls")
#     print("The colors of the rainbow upcomming")
#     rainbow()
#     break

# 6. Uppdatera gärna något annat gammalt program med getwch() och färger!

# list = ["item1", "item2", "item3"]

# def write_list():
#     os.system("cls")
#     for i, name in enumerate(list, 1):
#         print(Color.RED +f"{i}. {name}")
#     time.sleep(1)

# while True:
#     os.system("cls")
#     print(Color.BLUE + "Choose an alternative, 1 -Write list or 2 - Exit", end="")
#     keys = getwch()
#     if keys == "1":
#         write_list()
#     elif keys == "2":
#         break
#     else:
#         continue

# 7. ÖVERKURS: Skapa en egen modul och importera till ett program'
# color.py



