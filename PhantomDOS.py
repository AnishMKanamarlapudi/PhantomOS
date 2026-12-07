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
username = input("Please enter your username: ")
userpassword = input("Please enter your password: ")
print("Thank you for entering your information " + username + ". Please wait while we set up PhantomDOS for you.")
spin(5)
print("Setup complete! You can now use PhantomDOS. Enjoy!")
print("‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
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
print("Firstly, there is no gui, so navigating this computer requires you to use the command line.")
print("Secondly, there are no files or folders, so you cannot create or delete files or folders. You can only use the commands that are available. NO FILES ANYMORE!!!! &^#%&YHU")
print("Thirdly, there is no internet, so you cannot access the internet or any online services. You can only use the commands that are available. NO CONNECTIONS ANYMORE!!!! &^#%&YHU")
print("Thats about it. You can type help to call me. I'm Clippy and ready to assist!")
while True:
    command = input("C:\\Users\\" + username + "\\PhantomDOS\\System32\\PhantomDOS.exe> ")

    if command == "help":
        print("Hey, it seems as though you need help. Here are the available commands:")
        print("help - Shows this help message")
        print("time - Shows the current date and time")
        print("Apps - Shows the available apps in PhantomDOS")
        print("exit - Exits PhantomDOS and resets all of your settings. Warning")
    elif command == "time":
        show_datetime()
    elif command == "exit":
        print("Shutting down PhantomDOS...")
        spin(3)
        sys.exit()
    elif command == "":
        pass  
    elif command == "Apps":
        print("Here are the available apps in PhantomDOS:")
        print("1. Calculator")
        print("2. Photos")
        print("3. Documents")
        print("4. Music")
        print("5. Photos")
    elif command == "Calculator":
        print("Launching Calculator...")
        spin(2)
        while True:
            calc_command = input("C:\\Users\\" + username + "\\PhantomDOS\\System32\\Calculator.exe> ")
            if calc_command == "exit":
                print("Exiting Calculator...")
                spin(2)
                break
            calc_input1 = input("Enter the first number")
            calc_input2 = input("Enter the second number")
            calc_operator = input("Choose an operation: (A)dd, (M)ultiply, (S)ubtract, (D)ivide")
    
    elif command == "Photos":
        print("Launching Photos...")
        spin(2)
    
    elif command == "Documents":
        print("Launching Documents...")
        spin(2)
    
    elif command == "Music":
        print("Launching Music...")
        spin(2)
    
    else:
        print(command + " is not recognized as an internal or external command. Try typing help to talk to Clippy! Y0U N##@ #e!P")


