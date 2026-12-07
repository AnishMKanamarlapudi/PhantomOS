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
        print("Access granted. Welcome to PhantomDOS!")
        break
    else:
        print("Access denied. Incorrect password.")

while True:
    command = input("C:\\Users\\" + username + "\\PhantomDOS\\System32\\PhantomDOS.exe> ")

    if command == "help":
        print("Available commands: help, time, clear, exit,")
    elif command == "time":
        show_datetime()
    elif command == "exit":
        print("Shutting down PhantomDOS...")
        spin(3)
        sys.exit()
    elif command == "":
        pass  # Does nothing if the user just hits Enter, just like real Windows CMD
    else:
        print(f"'{command}' is not recognized as an internal or external command.")
