import random
import sys
import time
import os
import pyfiglet
import itertools
from datetime import datetime

def spin(seconds=5):
    spinner = itertools.cycle(["|", "/", "-", "\\"])
    end_time = time.time() + seconds

    while time.time() < end_time:
        sys.stdout.write(f"\r{next(spinner)}")
        sys.stdout.flush()
        time.sleep(0.1)

    sys.stdout.write("\r \r")  # Clears the spinner when finished
    sys.stdout.flush()

def show_datetime():
    now = datetime.now()
    print(now.strftime("%A, %B %d, %Y"))  # e.g., Monday, December 07, 2026
    print(now.strftime("%I:%M:%S %p"))     # e.g., 11:45:00 AM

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

#PhantomDOS By Anish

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
input("Press Enter to continue: ")

print("Welcome to the PhantomDOS Setup. Salutations from your new PC. Below, please enter your the USERNAME and PASSWORD if needed. A password is optional to access PhantomDOS. If you do not want a password, leave the password field blank.")
print("")
username = input("Please enter your username: ")
print("")
print("Note: keep your password something memorable, but not something which other people could easily guess.")
print("")
userpassword = input("Please enter a password for your computer: ")
print("")
print("Thank you for entering your information " + username + ". Please wait while we set up PhantomDOS for you.")
print("")
spin(5)
print("Setup complete! You can now use PhantomDOS. Enjoy!")
lock_screen()



print("Hey, its me its Clippy! Welcome to PhantomDOS! I am here to help you with your commands. If you need help, type 'help' and I will show you the available commands.")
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
print("Welcome to the PhantomDOS tutorial! In this tutorial, I will show you how to use the DOS. You will learn how to use the commands and how to navigate through the DOS. Let's get started!")
print("")
print("Firstly, there is no gui, so navigating this computer requires you to use the command line.")
print("")
print("Secondly, there are no files or folders, so you cannot create or delete files or folders. You can only use the commands that are available. NO FILES ANYMORE!!!! &^#%&YHU")
print("")
print("Thirdly, there is no internet, so you cannot access the internet or any online services. You can only use the commands that are available. NO CONNECTIONS ANYMORE!!!! &^#%&YHU")
print("")
print("Thats about it. You can type help to call me. I'm Clippy and ready to assist!")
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
    elif command == "time":
        show_datetime()
    elif command == "lock":
        print("Locking PhantomDOS...")
        spin(2)
        lock_screen()
    elif command == "exit":
        print("Shutting down PhantomDOS...")
        spin(3)
        sys.exit()
    elif command == "":
        pass  
    elif command == "apps":
        print("Here are the available apps in PhantomDOS:")
        print("1. Calculator - Type calc to open")
        print("2. Photos - Type pho to open")
        print("3. Documents - Type doc to open")
        print("4. Music - Type mus to open")
    elif command == "calc":
        print("Launching Calculator...")
        spin(2)
        print("Previous calculations:")
        print("0.134 + 89")
        print("How to escape")
        print("Shut-Down??")
        print("help")
        print("   ")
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
#End of the Calculator thing
    elif command == "pho":
        print("Launching Photos...")
        spin(2)
        print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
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
        print(pyfiglet.figlet_format("Photos", font="doom"))
        print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
        print("")
        print('      .-""""-.')
        print('     / .----. \\')
        print('    / /      \\ \\')
        print('   | |  .-.   | |')
        print('   | | (o o)  | |')
        print('   | |  \'-\'   | |')
        print('    \\ \\  _   / /')
        print('     \\ `\' `\' /')
        print('      \'-. .-\'')
        print('        | |')
        print('      .-\' \'-.')
        print('     /  .-.  \\')
        print('')
        print('    |  (   )  |')
        print('     \\  \'-\'  /')
        print('      \'-...-\'')
        print("")
        print("")
        print("------------------------------------------------")
        print("")
        print("")
        print('   .-"""""""-.')
        print('  /           \\')
        print(' |  .---. .---. |')
        print(' |  |o  | |  o| |')
        print(' |  \'---\' \'---\' |')
        print(' |      / \\      |')
        print(' |     /   \\     |')
        print('  \\   \'-----\'   /')
        print('   \'.  _   _  .\'')
        print('     | | | | |')
        print('     \'-\' \'-\' \'-\'')
        print("")
        print("")
        print("-----------------------------------------------")
        print("")
        print('      /\\      /\\')
        print('     /  \\____/  \\')
        print('    /  o      o  \\')
        print('   |      __      |')
        print('   |     /  \\     |')
        print('    \\   /    \\   /')
        print('     \'-\'      \'-\'')
        print("")
        print("_______________________________________________")

    elif command == "doc":
        print("Launching Documents...")
        spin(2)
    
    elif command == "mus":
        print("Launching Music...")
        spin(2)
    
    else:
        print(command + " is not recognized as an internal or external command. Try typing help to talk to Clippy! Y0U N##@ #e!P")



