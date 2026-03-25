import os
import time
import pyfiglet
from colorama import Fore, Style, init
import os



init(autoreset=True)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_image():
    print(Fore.GREEN + """             uu$$$$$$$$$$$uu
          uu$$$$$$$$$$$$$$$$$uu
         u$$$$$$$$$$$$$$$$$$$$$u
        u$$$$$$$$$$$$$$$$$$$$$$$u
       u$$$$$$$$$$$$$$$$$$$$$$$$$u
       u$$$$$$*   *$$$*   *$$$$$$u
       *$$$$*      u$u       $$$$*
        $$$u       u$u       u$$$
        $$$u      u$$$u      u$$$
         *$$$$uu$$$   $$$uu$$$$*
          *$$$$$$$*   *$$$$$$$*
            u$$$$$$$u$$$$$$$u
             u$*$*$*$*$*$*$u
  uuu        $$u$ $ $ $ $u$$       uuu
  u$$$$       $$$$$u$u$u$$$       u$$$$
  $$$$$uu      *$$$$$$$$$*     uu$$$$$$
u$$$$$$$$$$$uu    *****    uuuu$$$$$$$$$
$$$$***$$$$$$$$$$uuu   uu$$$$$$$$$***$$$*
 ***      **$$$$$$$$$$$uu **$***
          uuuu **$$$$$$$$$$uuu
 u$$$uuu$$$$$$$$$uu **$$$$$$$$$$$uuu$$$
 $$$$$$$$$$****           **$$$$$$$$$$$*
   *$$$$$*                      **$$$$**
     $$$*                         $$$$*""")

def run_PE():
    file = input(Fore.CYAN + "Enter the path and name of the file : ")
    os.system(f"python3 Extract/PE_main.py {file}")

def run_URL():
    os.system('python3 Extract/url_main.py')

def exit_program():
    print(Fore.RED + "\nExiting... Stay safe! 🔐")
    time.sleep(2)
    exit()

def start():
    
    
    print_image()
    banner = pyfiglet.figlet_format("ThreatSense")
    print(Fore.GREEN + banner)
    print(Fore.YELLOW + " Welcome to Anti-Malware Detector\n")
    print(Fore.CYAN + " 1. PE Scanner")
    print(Fore.CYAN + " 2. URL Scanner")
    print(Fore.CYAN + " 3. Exit\n")

    try:
        select = int(input(Fore.MAGENTA + "Enter your choice : "))
    except:
        print(Fore.RED + "Invalid input!")
        time.sleep(2)
        exit_program()

    if select == 1:
        run_PE()

    elif select == 2:
        run_URL()

    elif select == 3:
        exit_program()

    else:
        print(Fore.RED + "Bad input!")
        time.sleep(2)
        exit_program()

    choice = input(Fore.YELLOW + "\nDo you want to scan again? (y/n): ").lower()

    if choice == 'y':
        clear_screen()
        start()
    elif choice == 'n':
        exit_program()
    else:
        print(Fore.RED + "Invalid choice!")
        exit_program()


start()