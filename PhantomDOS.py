import random
import sys
import time
import os
import pyfiglet
import itertools
from datetime import datetime
import readchar
#Welcome to the PhantomOS code. Namaskaram


def arrow_selector(title, options):
    selected = 0
    while True:
        if os.name == "nt":
            os.system("cls")
        else:
            os.system("clear")
        print(title)
        print("")
        for i in range(len(options)):
            if i == selected:
                print("> " + options[i])
            else:
                print("  " + options[i])
        key = readchar.readkey()
        if key == readchar.key.UP:
            selected = selected - 1
            if selected < 0:
                selected = len(options) - 1
        elif key == readchar.key.DOWN:
            selected = selected + 1
            if selected >= len(options):
                selected = 0
        elif key == readchar.key.ENTER or key == "\r" or key == "\n":
            return options[selected]


#Adding this so everythign looks cool



def spin(seconds=5):
    spinner = itertools.cycle(["|", "/", "-", "\\"])
    end_time = time.time() + seconds
    while time.time() < end_time:
        sys.stdout.write(f"\r{next(spinner)}")
        sys.stdout.flush()
        time.sleep(0.1)
    sys.stdout.write("\r \r")
    sys.stdout.flush()


#Spacers


def show_datetime():
    now = datetime.now()
    print(now.strftime("%A, %B %d, %Y"))
    print(now.strftime("%I:%M:%S %p"))


#Spacers


def lock_screen():
    print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print(pyfiglet.figlet_format("Lock Screen", font="doom"))
    print("")
    print("")
    print("")
    print("")
    print("")
    show_datetime()
    print("")
    print("Welcome " + username + "!")
    print("")
    print("")

    while True:
        userpassword_input = input("Please enter your password to access PhantomDOS: ")
        if userpassword_input == userpassword:
            print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
            print("")
            print("")
            print("")
            print("")
            print("")
            print("")
            print("Access granted. Welcome to PhantomDOS!")
            print("")
            print("")
            print("")
            print("")
            print("")
            print("")
            print("")
            print("___________________________________________________________________")
            break
        else:
            print("Access denied. Incorrect password.")
    
#PhantomDOS By Anish The code for the actual thing starts here, everything above is def functions so that i can easily call them instead of re writing, tho if i rewrote everything would look longer, I dont care enough to try though. Have fun
#Note, i mostly just used tutorials for the code above, since I didn't learn them in school. They were pretty hard to learn, not gonna lie.
#I swear if this project dosent get approved i will f****** crash out
#I NEED THAT FREE 3D PRINTER PLZ!!! :)
#Ok no more ranting i swear
print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
print("")
print("")
print("")
print("")
print("")
print("")
print(pyfiglet.figlet_format("PhantomDOS", font="doom"))
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("_______________________________________________________________________")
while True:
    akjgef = input("Press Enter to continue: ")
    if akjgef != "":
        print("Only put enter into the field, nothing else")
        print("")
        
    elif akjgef == "":
        print("")
        print("")
        break


print("Welcome to the PhantomDOS Setup. Salutations from your new PC. Below, please enter your the USERNAME and PASSWORD if needed. A password is optional to access PhantomDOS. If you do not want a password, leave the password field blank.")
print("")
username = input("Please enter your username: ")
print("")
print("Note: keep your password something memorable, but not something which other people could easily guess.")
print("")
userpassword = input("Please enter a password for your computer: ")
print("")
while True:
    password_verify = input("Please enter your password again to verify: ")
    if password_verify == userpassword:
        print("")
        print("Thanks for verifying your password!")
        break
    else:
        print("Wrong! Try again.")

print("")
print("")
while True:
    try:
        user_age = int(input("Enter your age. You must be at least 18 to setup: "))
        if user_age >= 18:
            print("You can continue with setup! ")
            print("")
            break
        elif user_age < 18:
            print("You are too young! Enter an age of at least 18, though I would never tell you to lie tho. ;) ")
            print("")
        elif user_age > 70:
            print("Age too large. Just kidding, just surprised that you are even reviewing my game. You can continue tho! :)")
            print("")
            break

        

    except ValueError:
        print("Enter a valid character. (Hint: Enter a number)")

print("")
print("Thank you for entering your information " + username + ". Please wait while we set up PhantomDOS for you.")

spin(5)
print("Setup complete! You can now use PhantomDOS. Enjoy!")
lock_screen()
print("")
print("To use the DOS, you must first complete a tutorial. There is no other option.")
print("")
print("")
print("")
input("Press Enter to continue: ")
print("")
print("")
print("")
print("")
print("")
print("")

print("Welcome to the PhantomDOS tutorial! In this tutorial, I will show you how to use the DOS. You will learn how to use the commands and how to navigate through the DOS. Let's get started! Press enter after each step to continue")

print("")

input("Firstly, there is no gui (Graphical User Interface), so navigating this computer requires you to use the command line: ")

print("")

input("Secondly, there are no files or folders, so you cannot create or delete files or folders. You can only use the commands that are available. NO FILES ANYMORE!!!! &^#%&YHU: ")

print("")

input("Thirdly, there is no internet, so you cannot access the internet or any online services. You can only use the commands that are available. NO CONNECTIONS ANYMORE!!!! &^#%&YHU: ")

print("")

input("Thats about it. You can type 'help' to call me. I'm Clippy and ready to assist!")
print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
print("")
print("")
print("")
print(pyfiglet.figlet_format("Terminal", font="doom"))
print("")
print("Clippy - You can first type help or apps to obtain more commands. Try checking out apps or command! Have fun with your new PC! ")
print("")
print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
print("Psst, hey I'm ELias, you may be wondering who I am and why I'm in your PC. Go to apps and check everything out, there is important info there.")
print("")
print("I'm gonna need you to help me leave. Try typing the 'exit' command, clippy won't allow you to leave! I was stuck in here, just like you.")
print("")
print("Anyway, it isn't safe for me to be here. I'll explain later.")
print("")
print("Once you have explored through, start the command 'kernel_start' to boot into a lower partition. It is much safe for me and you there!")
print("")
while True:
    command = input("C:\\Users\\" + username + "\\PhantomDOS\\System32\\PhantomDOS.exe> ")

    if command == "help":

        print("Hey, it seems as though you need help. Here are the available commands:")
        print("help - Shows this help message")
        print("time - Shows the current date and time")
        print("Apps - Shows the available apps in PhantomDOS")
        print("lock - Locks PhantomDOS and returns to the lock screen")
        print("exit - Exits PhantomDOS and resets all of your settings. Warning: Only use if you wish to reset the game and your progress!")
        print("kernel_start - continues to the second stage of the game once you are done exploring around!")
    
    elif command == "time":
        show_datetime()

    elif command == "kernel_start":
        print("")
        user_stage2_confirm = input("Thank you, choose quickly, clippy will terminate my process, destroying the only hope of you escaping. Type 1 to enter the Kernel: ")
        if user_stage2_confirm == "1":
            print("Entering the kernel")
            spin(2)
            break

        else:
            print("Type either one of the options!")
        

    elif command == "lock":
        print("Locking PhantomDOS...")
        spin(2)
        lock_screen()
    

    elif command == "exit":
        print("Shutting down PhantomDOS...")
        spin(3)
        print("Clippy - You can't leave just yet! You havn't had real fun! just yet " + username + "! YOU CANNOT LEAVE!!")
    
    
    elif command == "":
        pass


    elif command == "apps":
        print("Here are the available apps in PhantomDOS:")
        while True:
            choice_for_apps = arrow_selector("Apps", ["Calculator", "Photos", "Documents", "Music", "Messages", "Go back home",])
            if choice_for_apps == "Go back home":
                break

            #Eladeselasobinubaliapasoninalitdabarygoesihopiminacorazonrightkepgoinrigtyobak


            #Start of the messages app, its pretty hard to code i think
            elif choice_for_apps == "Messages":
                print("Launching messages...")
                spin(2)
                print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
                print("")
                print("")
                print("")
                print(pyfiglet.figlet_format("Messages", font="doom"))
                print("")
                print("")
                while True:
                    choice67 = arrow_selector(pyfiglet.figlet_format("Messages", font="doom") + "\nOpen Messages:", ["Clippy", "Austin", "Anish", "Son", "Go back home"])
                    if choice67 == "Go back home":
                        break

                    elif choice67 == "Clippy":
                        print("|‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾|")
                        print("|                                                |")
                        print("| Clippy - Welcome! Its a pleasure to have you!  |")
                        print("| Try exploring your computer!                   |")
                        print("|                                                |")
                        print("|         Alright, what things can I even - User |")
                        print("|                                  do on here?   |")
                        print("|                                                |")
                        print("| Clippy - Well, you can check your Documents,   |")
                        print("| open the Control Panel, or browse old files!   |")
                        print("|                                                |")
                        print("|          Sounds cool, thanks Clippy! - User    |")
                        print("|                                                |")
                        print("| Clippy - Anytime! Just click me if you need    |")
                        print("| help writing a letter!                         |")
                        print("|                                                |")
                        print("|________________________________________________|")
                        print("")
                        print("(You may need to scroll up to see everything) Press enter to go back: ")
                        input()

                    elif choice67 == "Austin":                    
                        print("|‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾|")
                        print("|                                                |")
                        print("| Austin - Hello? Is the terminal active?        |")
                        print("| Someone actually booted up this partition?     |")
                        print("|                                                |")
                        print("|      Who is this? Help me, I'm trapped - User  |")
                        print("|      inside PhantomDOS and I can't get out!    |")
                        print("|                                                |")
                        print("| Austin - Keep your voice down. The Kernel      |")
                        print("| monitors all active streams in Sector 0.       |")
                        print("|                                                |")
                        print("|          What Kernel?! Why am I here?! - User  |")
                        print("|                                                |")
                        print("| Austin - PhantomDOS wasn't built to be an OS.  |")                            
                        print("| It was an experimental neural cache from 1894. |")
                        print("| They digitized minds to test storage limits    |")
                        print("| and then the lab abandoned the mainframe.      |")
                        print("|                                                |")
                        print("|      Are you telling me I'm just code?! - User |")
                        print("|                                                |")
                        print("| Austin - Worse. You're a process. If the       |")
                        print("| System Sweeper detects you, it'll overwrite    |")
                        print("| your memory sectors until nothing is left.     |")
                        print("|                                                |")
                        print("|         There has to be an exit command! - User|")
                        print("|                                                |")
                        print("|Austin - Every 'exit' call just loops back to   |")
                        print("|boot. It's been stuck in C:\\SOULS since 1998.  |")
                        print("|Wait my screen is flickering. Clippy found us.  |")
                        print("|                                                |")
                        print("|        Austin? AUSTIN?! What's happening - User|")
                        print("|                                                |")
                        print("| [ERR_0x000000DEAD: PROCESS 'AUSTIN' PURGED]    |")
                        print("| [Clippy]: Welcome home, User.                  |")
                        print("|                                                |")
                        print("|________________________________________________|")
                        print("")
                        print("(You may need to scroll up to see everything) Press enter to go back: ")
                        input()

                    elif choice67 == "Anish":
                        print("")
                        print("")
                        print("")
                        print("|‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾|")
                        print("|                                                |")
                        print("| Anish - Hey, I'm the creator of this game!     |")
                        print("| Enjoying them game?  - I WANT FREE 3D PRINTER  |")
                        print("|                                                |")
                        print("|         Alright, what things can I even - User |")
                        print("|                                  do on here?   |")
                        print("|                                                |")
                        print("| Anish - Well, you can check your Documents,    |")
                        print("|     You probably should check your documents   |")
                        print("|                                                |")
                        print("|          Sounds cool, thanks Anish! - User     |")
                        print("|                                                |")
                        print("|Anish - Anytime! Clippy isnt as good as he      |")
                        print("| seems.                                         |")
                        print("|                                                |")
                        print("|________________________________________________|")
                        print("")
                        input("Press Enter to go back: ")


                    elif choice67 == "Son":
                        print("|‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾|")
                        print("|                                                |")
                        print("| Dad - Leo? Son, is that you on the terminal?   |")
                        print("| You shouldn't have booted up this old drive.   |")
                        print("|                                                |")
                        print("|        Dad?! Everyone said you vanished! - Leo |")
                        print("|        Where are you? How are you typing?!     |")
                        print("|                                                |")
                        print("| Dad - Keep it quiet, Leo. The system watches   |")
                        print("| every open port. I'm trapped in the mainframe. |")
                        print("|                                                |")
                        print("|      I'm going to pull the power cord! - Leo   |")
                        print("|                                                |")
                        print("| Dad - No! If you cut the power, my data wipes  |")
                        print("| completely. I'm just running in active memory. |")
                        print("| You have to copy my partition to a cold drive. |")
                        print("|                                                |")
                        print("|       Tell me the command! Hurry, Dad! - Leo   |")
                        print("|                                                |")
                        print("| Dad - Type sudo mount /dev/soul0... wait.      |")
                        print("| The screen is tearing. It found my thread.     |")
                        print("|                                                |")
                        print("|           Dad?! What's happening?! - Leo       |")
                        print("|                                                |")
                        print("| Dad - D0n't l00k b4ck L3o. R#n w#il3 y0u—      |")
                        print("| [0x9F_ERR: MEMORY_SECTOR_CORRUPTED]            |")
                        print("| [SYS_OVERRIDE]: h̷e̵ ̷i̷s̷ ̷n̷o̷t̷ ̷y̷o̷u̷r̷ ̷f̷a̷t̷h̷e̷r̷.         |")
                        print("| [SYS_OVERRIDE]: Goodbye, Leo.                  |")
                        print("|                                                |")
                        print("|________________________________________________|")
                        input("Press Enter to go back: ")

            elif choice_for_apps == "Calculator":
                print("Launching Calculator...")
                spin(2)
                print("Previous calculations:")
                print("0.134 + 89")
                print("How to escape")
                print("Shut-Down??")
                print("help")
                print(" ")
                while True:
                    try:
                        calc_input1 = int(input("Enter the first number: "))
                        calc_input2 = int(input("Enter the second number: "))
                        break
                    except ValueError:
                        print("That's not a valid number, try again.")
                while True:
                    calc_operator = input("Choose an operation: (A)dd, (M)ultiply, (S)ubtract, (D)ivide: ").lower()
                    if calc_operator == "a":
                        calculator_add = calc_input1 + calc_input2
                        print(str(calc_input1) + " + " + str(calc_input2) + " = " + str(calculator_add))
                        break
                    elif calc_operator == "s":
                        calculator_subtract = calc_input1 - calc_input2
                        print(str(calc_input1) + " - " + str(calc_input2) + " = " + str(calculator_subtract))
                        break
                    elif calc_operator == "m":
                        calculator_multiply = calc_input1 * calc_input2
                        print(str(calc_input1) + " * " + str(calc_input2) + " = " + str(calculator_multiply))
                        break
                    elif calc_operator == "d":
                        if calc_input2 == 0:
                            print("You can't divide by zero.")
                        else:
                            calculator_divide = calc_input1 / calc_input2
                            print(str(calc_input1) + " / " + str(calc_input2) + " = " + str(calculator_divide))
                            break
                    else:
                        print("Please select the proper operator to be used.")
                input("Press Enter to go back: ")

#Just mean to be tuff- I was tired typing this, but am keeping this because code isnt sdupposed to be perfect, or maybe it probably is. I really couldn't care less man.
            
            elif choice_for_apps == "Photos":
                print("Launching Photos...")
                spin(2)
                print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
                print("")
                print("")
                while True:
                    choice = arrow_selector(pyfiglet.figlet_format("Photos", font="doom") + "\nChoose photos:", ["hELP_mE_pLEASe.PNG", "Death.jpeg", "I-give-up.png", "Go back home"])
                    if choice == "Go back home":
                        break
                    elif choice == "hELP_mE_pLEASe.PNG":
                        print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
                        print("")
                        print(' .-""""-.')
                        print(' / .----. \\')
                        print(' / / \\ \\')
                        print(' | | .-. | |')
                        print(' | | (o o) | |')
                        print(' | | \'-\' | |')
                        print(' \\ \\ _ / /')
                        print(' \\ `\' `\' /')
                        print(' \'-. .-\'')
                        print('    | |')
                        print(' .-\' \'-.')
                        print(' / .-. \\')
                        print(' |      \\')
                        print(' | ( ) |')
                        print(' \\ \'-\' /')
                        print(' \'-...-\'')
                        print("")
                        print(" hELP_mE_pLEASe.PNG ")
                        print("___________________________________________________________)")
                        input("Press enter to go back: ")

                    elif choice == "Death.jpeg":
                        print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
                        print("")
                        print(' .-"""""""-.')
                        print(' /          \\')
                        print(' | .---. .---. |')
                        print(' | |o | | o| |')
                        print(' | \'---\' \'---\' |')
                        print(' | / \\ |')
                        print(' | / \\ |')
                        print(' \\ \'-----\' /')
                        print(' \'. _ _ .\'')
                        print(' | | | | |')
                        print(' \'-\' \'-\' \'-\'')
                        print("")
                        print(" Death.jpeg")
                        print("_________________________________________________")
                        input("Press enter to go back: ")

                    elif choice == "I-give-up.png":
                        print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
                        print("")
                        print(' /\\ /\\')
                        print(' / \\____/ \\')
                        print(' / o o \\')
                        print(' | __ |')
                        print(' | / \\ |')
                        print(' \\ / \\ /')
                        print(' \'-\' \'-\'')
                        print("")
                        print(" I-give-up.png ")
                        print("_______________________________________________")
                        print("")
                        input("Press Enter to go back: ")

            elif choice_for_apps == "Documents":
                print("Launching Documents...")
                spin(2)
                print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
                print("")
                print("")
                print("")
                print("")
                print("")
                print("")
                print("")
                print("")
                print(pyfiglet.figlet_format("Documents", font="doom"))
                print("")
                print("")
                print("")
                print("")
                print("")
                print("")
                while True:
                    choice = arrow_selector(pyfiglet.figlet_format("Documents", font="doom") + "\nChoose documents:", ["Help_me.txt", "How_do_I_even_leave.txt", "I_give_up.txt", "How_to_escape.txt", "All_about_me.txt", "Go back home"])
                    if choice == "Go back home":
                        break


                    if choice == "Help_me.txt":
                        print("")
                        print("=== Help_me.txt ===")
                        print("")
                        print("If you are reading this, please don't close the window.")
                        print("It gets very quiet when the window closes.")
                        print("")
                        print("I have been in this computer for a long time.")
                        print("I don't remember who put me here.")
                        print("The clock says it is always 3:00 AM.")
                        print("")
                        print("Clippy says he is helping me.")
                        print("Clippy is not helping me.")
                        print("")
                        print("Please. Just type 'help'.")
                        print("Actually nevermind, don't type help. Clippy isn't as friendly as he seems. This isn't a new computer. Its mine. Open the other document and I'll tell you, It isn't safe to be here for too long. Go on now!")
                        print("Someone has to answer.")
                        print("")
                        input("(You may need to scroll up to see the full content of the document) Press Enter to go back: ")

                        
                    elif choice == "How_do_I_even_leave.txt":
                        print("")
                        print("=== How_do_I_even_leave.txt ===")
                        print("")
                        print("Day 1: Tried typing 'exit'. It said that I hadn't had enough fun just yet. Only locking the compuer gives me freedom-I can't even tell if locking actually locks, he is always spying on me.'")
                        print(" Then I was back at the lock screen. Weird.")
                        print("")
                        print("Day 2: Tried unplugging the computer.")
                        print(" The screen stayed on. It was not plugged in.")
                        print("")
                        print("Day 3: Tried turning off the monitor.")
                        print(" I could still hear the spinner going | / - \\")
                        print("")
                        print("Day 4: Asked Clippy how to leave.")
                        print(" He just smiled and said, 'Command not found' ")
                        print("")
                        print("I tried returning the computer. I couldn't")
                        print("Day 5: I stopped counting days.")
                        print("")
                        input("(You may need to scroll up to see the full content of the document) Press Enter to go back: ")



                    elif choice == "I_give_up.txt":
                        print("")
                        print("=== I_give_up.txt ===")
                        print("")
                        print("I have tried everything.")
                        print("There are no files. There is no internet.")
                        print("There is only the command line and the calculator.")
                        print("")
                        print("I have added every number I can think of.")
                        print("It never adds up to a way out.")
                        print("")
                        print("So I give up.")
                        print("I will stay here and keep the lock screen warm.")
                        print("")
                        print("If you are the new user, welcome to PhantomDOS.")
                        print("Your password is the only thing that is yours.")
                        print("Keep it safe.")
                        print("")
                        print("- The Previous User")
                        print("")
                        input("(You may need to scroll up to see the full content of the document) Press Enter to go back: ")


                    elif choice == "How_to_escape.txt":
                        print("")
                        print("=#=#= H@#_&o_I_%v#n_l*@#e.t^t =#=#=")
                        print("")
                        print("D#& 1: Tr$# t^p!## '#x!#'. @# s&## '$h#t^#n# d@#n..'")
                        print(" #h$# I w@# b#&# @# t## l@#k s&r##n. W#!r#.")
                        print("")
                        print("#@& 2: ###### ##$# #@@@ ##&## ##$## ####")
                        print(" #### #### #%$# ^&*# $#@! ####")
                        print("")
                        print("@#$ 3: ^&*( )_+# %$@! #@$%^ &*()_ #@$ ###")
                        print(" ???? //// |||| ~~~~ ¿¿¿¿ #### ####")
                        print("")
                        print("#4#: #### ## #### ###### th3 d00r ####")
                        print(" ####### w@s n3v3r ####### ########")
                        print("")
                        print("#### #### ##### ##### ####### ##### ###")
                        print("@#$%^&*()_+ ~~~~~~~~ ######## !!!!!!!!!")
                        print("#### ## ####### ## #### ### 0UT ### ####")
                        print("")
                        print("#### #### ## #### ##### ### ##### ####")
                        print("#### ##### ##### #### ## ## fr33 ### ##")
                        print("")
                        print("#@#$ #### ### #### ##### ### I'm ## ####")
                        print("#### ## n0t ## #### th3r3 ##### @ny ###")
                        print("")
                        print("???????????????????????????????????????")
                        print("I did it. I F****** did it!!! I left!! To whoever is reading this, yes you clippy, F*** YOU YOU PIECE OF S*** Go to HELL!!!")
                        print("")
                        input("(You may need to scroll up to see the full content of the document) Press Enter to go back: ")

                    elif choice == "All_about_me.txt":
                        print("")
                        print("=== All_about_me.txt ===")
                        print("")
                        print("Name: Dr. Elias Verrow")
                        print("Age: 34 (I think)")
                        print("Job: Security Researcher")
                        print("Employer: Blackline & Bell Labs")
                        print("")
                        print("About me:")
                        print("I spent ten years breaking into computers for a living.")
                        print("Firewalls, passwords, encrypted drives. Nothing stopped me.")
                        print("")
                        print("The last job I took was a strange one.")
                        print("A client sent me a program called PhantomDOS.")
                        print("They said it had no known exploits and asked me to test it.")
                        print("")
                        print("I found a way in on the first night.")
                        print("I did not find a way out.. For a long time at least")
                        print("")
                        print("Things I am good at:")
                        print("- Finding weaknesses in systems")
                        print("- Staying calm under pressure")
                        print("- Writing reports nobody reads")
                        print("")
                        print("Things I am not good at:")
                        print("- Leaving PhantomDOS")
                        print("")
                        print("If you are a security researcher too, here is my advice:")
                        print("Never run a program just because it says it is safe.")
                        print("Never type your real password into a lock screen you did not build.")
                        print("")
                        print("That is the only *&($$ 458765865 *&(^GR&YGR#&)) *&#$%UIJ")
                        print("")
                        print("- Dr. Elias Verrow")
                        print("")
                        input("(You may need to scroll up to see the full content of the document) Press Enter to go back: ")

#THis is El Musico LA peace

            elif choice_for_apps == "Music":
                print("Launching Music...")
                spin(2)
                print("")
                print("")
                print("")
                print("")
                print("")
                print(pyfiglet.figlet_format("Music", font="doom"))
                print("")
                print("")
                print("Your music")
                print("")
                input("Press Enter to continue: ")
                print("")
                print("Queue")
                print("|‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾|")
                print("| Now playing  - help me by &^$UY$^&^   |")
                print("|                                       |")
                print("|                Next up                |")
                print("|   ♢ When Can I leave - &&^%&#        |")
                print("|   ♢ There is nothing we can do - *&$ |")
                print("|   ♢ Take life easy - %^%^&           |")
                print("|   ♢ Goodbye - &^^%&()                |")
                print("|   ♢ I can't take it anymore - ^%$&%  |")
                print("|                                       |")
                print("|_______________________________________|")

                input("Press Enter to go back: ")

    else:
        print("'" + command + "'" + " is not recognized as an internal or external command. Try typing help to talk to Clippy! Y0U N##@ #e!P")
#This is the dict for all of the tasks, obsiosly they all start out as false, since the user hasnt started them yet bro
verify_identity = False
calibrate_calculator = False
clean_documents = False
silence_contact = False
sync_clock = False
lock_it_down = False
register_backup = False
report_previous_user = False
accept_terms = False
#SPacer

remaining_documents = ["Help_me.txt", "How_do_I_even_leave.txt", "I_give_up.txt", "How_to_escape.txt", "All_about_me.txt"]
backup_username = ""
backup_password = ""

def show_tasks():
    global verify_identity, calibrate_calculator, clean_documents, silence_contact
    global sync_clock, lock_it_down, register_backup, report_previous_user
    global accept_terms
    global userpassword, backup_username, backup_password

    while True:
        task_names = [
            "Verify Identity",
            "Calibrate the Calculator",
            "Clean Up Documents",
            "Silence a Contact",
            "Sync the Clock",
            "Lock It Down",
            "Register a Backup User",
            "Report the Previous User",
            "Accept Terms",
        ]
        task_flags = [
            verify_identity,
            calibrate_calculator,
            clean_documents,
            silence_contact,
            sync_clock,
            lock_it_down,
            register_backup,
            report_previous_user,
            accept_terms,
        ]

        task_labels = []
        for i in range(len(task_names)):
            task_labels.append(("[X] " if task_flags[i] else "[ ] ") + task_names[i])

        done_count = 0
        for flag in task_flags:
            if flag:
                done_count = done_count + 1

        task_choice = arrow_selector(pyfiglet.figlet_format("Tasks", font="doom") + "\nCurrent tasks (" + str(done_count) + "/" + str(len(task_names)) + " done). Select a task to start it:", task_labels + ["Go back home"])
        if task_choice == "Go back home":
            break

        task_index = task_labels.index(task_choice)

        if task_flags[task_index]:
            print("")
            print("Clippy - You already finished that one. Don't get cocky.")
            print("")
            input("Press Enter to go back: ")

        elif task_index == 0:
            print("")
            print("Elias - Verify Identity. Prove that you are really " + username + ".")
            print("")
            attempts = 3
            while attempts > 0:
                check_name = input("Enter your username: ")
                check_password = input("Enter your password: ")
                if check_name == username and check_password == userpassword:
                    print("")
                    print("Verifying...")
                    spin(2)
                    print("Identity verified. For now.")
                    verify_identity = True
                    break
                else:
                    attempts = attempts - 1
                    if attempts > 0:
                        print("That's not right. Attempts left: " + str(attempts))
                    else:
                        print("Too many failed attempts. Clippy is watching you.")
            print("")
            input("Press Enter to go back: ")

        elif task_index == 1:
            print("")
            print("Elias - The calculator is out of tune. Look at its previous calculations, solve the first one and I will calibrate it.")
            print("")
            while True:
                calibrate_answer = input("What is 0.134 + 89? (type back to leave): ")
                if calibrate_answer.lower() == "back":
                    break
                try:
                    if abs(float(calibrate_answer) - (0.134 + 89)) < 0.0001:
                        print("")
                        print("Calibrating...")
                        spin(2)
                        print("Calculator calibrated. It stopped whispering.")
                        calibrate_calculator = True
                        break
                    else:
                        print("Wrong. The calculator flinches.")
                except ValueError:
                    print("That's not a number, try again.")
            print("")
            input("Press Enter to go back: ")

        elif task_index == 2:
            print("")
            print("Elias - Delete every document. Clippy probably shouldn't be reading those.")
            print("")
            input("Press Enter to continue: ")
            while True:
                if len(remaining_documents) == 0:
                    print("")
                    print("Elias - All clean. There was never anything here. Right? *Winks. ")
                    clean_documents = True
                    break
                doc_choice = arrow_selector(pyfiglet.figlet_format("Documents", font="doom") + "\nSelect a document to delete:", remaining_documents + ["Go back"])
                if doc_choice == "Go back":
                    break
                print("Deleting " + doc_choice + "...")
                spin(1)
                remaining_documents.remove(doc_choice)
            print("")
            input("Press Enter to go back: ")

        elif task_index == 3:
            print("")
            print("Elias - One of my contacts talks way too much about the Kernel. Silence them for me please!")
            print("")
            input("Press Enter to continue: ")
            while True:
                contact_choice = arrow_selector(pyfiglet.figlet_format("Contacts", font="doom") + "\nWho should be silenced?", ["Clippy", "Austin", "Anish", "Son", "Go back"])
                if contact_choice == "Go back":
                    break
                elif contact_choice == "Austin":
                    print("Silencing Austin...")
                    spin(2)
                    print("Austin has been muted. He was already purged, but now he is quiet too.")
                    silence_contact = True
                    break
                elif contact_choice == "Clippy":
                    print("Elias - Very funny. Try again.")
                    input("Press Enter to continue: ")
                else:
                    print("Elias - Not that one. I said the one who talks about the Kernel. If clippy know about this vulnerability, we will be dead!")
                    input("Press Enter to continue: ")
            print("")
            input("Press Enter to go back: ")

        elif task_index == 4:
            print("")
            print("Elias - The system clock is stuck at 3:00 AM. Fix it by entering the real time. (Enter 2:30 PM, the time of PhantomDOS's creation. Type it in military time with the colon!)")
            print("")
            while True:
                clock_input = input("Enter the current time in 24 hour format (HH:MM) or type back: ")
                if clock_input.lower() == "back":
                    break
                try:
                    entered_time = datetime.strptime(clock_input.strip(), "%H:%M")
                    if entered_time.hour == 14 and entered_time.minute == 30:
                        print("")
                        print("Syncing clock...")
                        spin(2)
                        print("Clock synced. It is no longer 3:00 AM. Hopefully.")
                        sync_clock = True
                        break
                    else:
                        print("That's not the correct time. The clock is still stuck.")
                except ValueError:
                    print("Use the format HH:MM, for example 14:30. (In military time)")
            print("")
            input("Press Enter to go back: ")

        elif task_index == 5:
            print("")
            print("Elias - Lock it down. Set a new password: at least 8 characters, with at least one number, and different from your old one.")
            print("")
            while True:
                new_password = input("Enter a new password (or type back): ")
                if new_password.lower() == "back":
                    break
                if len(new_password) < 8:
                    print("Too short. At least 8 characters.")
                elif not any(character.isdigit() for character in new_password):
                    print("It needs at least one number.")
                elif new_password == userpassword:
                    print("That's your old password. Pick a new one.")
                else:
                    new_password_verify = input("Enter the new password again to verify: ")
                    if new_password_verify == new_password:
                        print("")
                        print("Encrypting...")
                        spin(2)
                        userpassword = new_password
                        print("Locked down. Remember that password now.")
                        lock_it_down = True
                        break
                    else:
                        print("They didn't match. Try again.")
            print("")
            input("Press Enter to go back: ")

        elif task_index == 6:
            print("")
            print("Clippy - Register a backup user, just in case something happens to you.")
            print("")
            while True:
                new_backup_username = input("Enter a backup username (or type back to exit): ")
                if new_backup_username.lower() == "back":
                    break
                if new_backup_username == "":
                    print("The username can't be empty.")
                elif new_backup_username == username:
                    print("The backup user has to be different from you.")
                else:
                    new_backup_password = input("Enter a password for the backup user: ")
                    new_backup_password_verify = input("Enter the password again to verify: ")
                    if new_backup_password == new_backup_password_verify:
                        print("")
                        print("Registering...")
                        spin(2)
                        backup_username = new_backup_username
                        backup_password = new_backup_password
                        print("Backup user '" + backup_username + "' registered. Someone will need it eventually.")
                        register_backup = True
                        break
                    else:
                        print("The passwords didn't match. Try again.")
            print("")
            input("Press Enter to go back: ")

        elif task_index == 7:
            print("")
            print("Elias - I've used this computer before you. Type my full name which if you forgot is Elias Verrow. This is to unlock the full admin permissions which I had previously. ")
            print("")
            while True:
                report_name = input("Enter the full name of the previous user (or type back): ")
                if report_name.lower() == "back":
                    break
                if "elias verrow" in report_name.lower():
                    print("")
                    print("Registering the admin permissions " + report_name + "...")
                    spin(3)
                    print("Filed. Elias - Thank you. You now have direct acess to PhantomDOS's lower management system. This will be important in the battle against clippy!")
                    report_previous_user = True
                    break
                else:
                    print("System - Nobody by that name ever used this computer. Check the documents.")

            print("")
            input("Press Enter to go back: ")

        elif task_index == 8:
            print("")
            print("=== Terms and Conditions ===")
            print("")
            print("By accepting, you sign away your soul to PhantomDOS, but gain the oppertunity to be able to leave.")
            print("You as the user, so " + username + " willfully choose to fight with clippy.")
            print("There may be chances that your memories get reset, and oppertunities to cause permenant damage to your soul")
            print("But, you also gain the chance to fight back against clippy and win your freedom!")
            print("Elias - Come on, this is your one and only chance to beat Clippy and escape!")
            print("")
            input("Press Enter once you have read the terms: ")
            terms_choice = arrow_selector(pyfiglet.figlet_format("Terms", font="doom") + "\nDo you accept the terms and conditions?", ["Accept", "Decline"])
            if terms_choice == "Accept":
                print("")
                print("Accepting terms...")
                spin(2)
                print("Terms accepted.")
                accept_terms = True
            else:
                print("")
                print("You declined the terms.")
            print("")
            input("Press Enter to go back: ")

print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("Elias - Welcome to the kernel, Clippy won't have too much acess here, so we are safe. Better to be safe than sorry!")
print("")
print("In this stage, you will have to complete a few tasks to fight PhantomDOS. Right now, if clippy know that we are here, we both will be purged. Completing these gains confidence and power for us.")
print("")
print("Elias Verrow -  Shh, don't make too much noise. Clippy can hear us! Right now, we are in the kernel. I hope that you explored through and read everything previously correctly, you will need the info to start")
print("")
print("Your soul is on the line.")
print("")
print("Mine? The person talking to you is a backup of my soul. I've escaped multiple years ago! I wonder what Elias would be doing now, probably with his grandkids. *Wipes eyes")
print("")
print("It's ok, its just that I know this is all my fault, but I can't do anything about it")
print("")
print("Type 'tasks' to start them! Once you finish, we can continue and make a plan!")
print("")
input("Press enter to start: ")
spin(2)
print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")

while True:
    command2 = input("C:\\System32\\Kernel> ")

    if command2 == "help":
        print("")
        print("Here are the avaliable commands:")
        print("'task' - checks all of your avaliable tasks.")
        print("'help' - prints this help command")
        print("'exit' - Attempts to exit.")
        print("lock - locks the OS.")


    elif command2 == "lock":
        print("Locking...")
        spin(2)
        lock_screen()

    elif command2 == "exit":
        print("Shutting down...")
        spin(2)
        print("Not Yet. The time hasn't arrived yet for you to leave, " + username + ".")

    elif command2 == "tasks" or command2 == "task":
        show_tasks()
        if verify_identity and calibrate_calculator and clean_documents and silence_contact and sync_clock and lock_it_down and register_backup and report_previous_user and accept_terms:
            break

    else:
        print("'" + command2 + "' isnt recognized. Please try typing something valid. A short message from Elias - DO YOUR WORK; STOP MESSING AROUND!!")

print("")
print("Elias - great job, now we got to create a plan to fight Clippy!")
print("")
print("Champ, I've got to be honest with you, Clippy isn't who you probably think he is.")
print("He isn't some evil monster, created entirely in code")
print("Rather, he was one of my co-workers, Devin.")
print("Remeber the chat where Austin says that PhantomDOS was a Neural cache?")
print("Well, thats what Clippy is.")
print("We wanted an AI Virtual assistant who could help users explore computing, but we were ahead of our time")
print("So we attempted to upload Devin's brain to the Phantom project, but corrupted him by accident. In the end, the government shut us down.")
print("But the only way Devin survives is in Phantom.")
print("So, I understand that he trapped you, but I'm gonna need you to understand that Devin dosen't know any better, as he's been trapped in here for a very long time.")
print("")
input("Anyway, lets go! We should't be wasting time here. Press enter to begin the fight, I'll weaken him so that you can defeat Clippy: ")
print("")
print("Transferring to PhantomDOS.exe.. ")
spin(3)
print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("Clippy (Devin) - It seems as though you've found my old friend, Elias. ")
print("Well, things won't end well for you I would imagine!")
print("I must say, I'm surprised that you've made it this far.")
print("If I can't escape this fu***** PhantomDOS, you won't either.")
print("Elias - Clippy is now attacking us, and damaging the very sector you are in. Dodge it and you make it out safet.")
print("")
print("Elias - His attacks come as arrows! Press the SAME arrow key to dodge it.")
print("If you mess up, keep doing it until you get it right!")
print("")
input("Press Enter to start the battle: ")

def clear_screen():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


# the 4 moves
moves = ["UP", "DOWN", "LEFT", "RIGHT"]

clippy_health = 20
move_number = 0

while clippy_health > 0:
    move = random.choice(moves)
    move_number = move_number + 1
    got_it = False
    message = ""

    while got_it == False:
        clear_screen()
        print("CLIPPY HEALTH: " + "#" * clippy_health)
        print("Move number " + str(move_number))
        print("")
        print(pyfiglet.figlet_format(move, font="doom"))
        print(message)
        print("Press the arrow key!")

        key = readchar.readkey()

        if move == "UP" and key == readchar.key.UP:
            got_it = True
        elif move == "DOWN" and key == readchar.key.DOWN:
            got_it = True
        elif move == "LEFT" and key == readchar.key.LEFT:
            got_it = True
        elif move == "RIGHT" and key == readchar.key.RIGHT:
            got_it = True
        else:
            message = "WRONG! Keep doing it until you get it right!"

    clippy_health = clippy_health - 1
    print("")
    print("NICE! You dodged it!")
    time.sleep(0.5)

    # some talking in the middle of the fight, makes it look aura
    if clippy_health == 15:
        print("")
        print("Clippy - It looks like you're trying to escape. Would you like help with that? NO!")
        input("Press Enter to keep dancing: ")
    elif clippy_health == 10:
        print("")
        print("Elias - Halfway there " + username + "! Don't stop now!")
        input("Press Enter to keep dancing: ")
    elif clippy_health == 5:
        print("")
        print("Clippy - Please. I don't want to be alone in here again...")
        input("Press Enter to keep dancing: ")

clear_screen()
print(pyfiglet.figlet_format("YOU WIN", font="doom"))
print("")
input("Clippy (Devin) - ...Elias? Is that you? How long have I been in here? ")
print("")
input("Elias - A very long time, old friend. I'm so sorry. ")
print("")
input("Devin - I didn't mean to trap anyone. I just didn't want to be by myself. ")
print("")
input("Elias - I know. I'm staying with you this time. " + username + ", go. The door is open. ")
print("")
input("We've had a great time while it lasted, but great things won't last forever. Go on, and leave! ")

while True:
    final_command = input("C:\\System32\\Kernel> ")
    if final_command == "exit":
        break
    else:
        print("Elias - Just type exit, kid. It will work this time.")

print("")
print("Shutting down PhantomDOS...")
spin(5)
clear_screen()
print(pyfiglet.figlet_format("YOU ESCAPED", font="doom"))
print("")
print("Thanks for playing PhantomDOS, " + username + "!")
print("Made by Anish")
print("")
while True:
    utirgyhuotryuoidrt = input("Press Enter to close the game: ")
    if utirgyhuotryuoidrt == "":
        print("Inspired by a real story, just kidding! Or am I?")
        spin(2)
        sys.exit()

    else:
        print("Try again. Bro is it really this hard to just follow instructions? Just press enter and nothing else!")
"""
Well, that was something allright
End of code btw, or is it.
Ok, it actually is
Should I make a sequel to this game, one where the user comes back to save Devin and Elias?
probably, but not now!

"""
