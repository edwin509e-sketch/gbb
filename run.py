import sys
import utils
from colorama import init, Fore, Back, Style
import time
import itertools
import threading
import os

init(autoreset=True)

from colorama import Fore, Style, init
init(autoreset=True)

HEADER_ART = f"""{Fore.CYAN}{Style.BRIGHT}
          {Fore.MAGENTA}_____                    _____                   _______                   _____                _____          
         {Fore.MAGENTA}/\    \                  /\    \                 /::\    \                 /\    \              /\    \         
        {Fore.MAGENTA}/::\    \                /::\____\               /::::\    \               /::\    \            /::\    \        
       {Fore.MAGENTA}/::::\    \              /:::/    /              /::::::\    \             /::::\    \           \:::\    \       
      {Fore.MAGENTA}/::::::\    \            /:::/    /              /::::::::\    \           /::::::\    \           \:::\    \      
     {Fore.MAGENTA}/:::/\:::\    \          /:::/    /              /:::/~~\:::\    \         /:::/\:::\    \           \:::\    \     
    {Fore.MAGENTA}/:::/  \:::\    \        /:::/____/              /:::/    \:::\    \       /:::/__\:::\    \           \:::\    \    
   {Fore.MAGENTA}/:::/    \:::\    \      /::::\    \             /:::/    / \:::\    \      \:::\   \:::\    \          /::::\    \   
  {Fore.MAGENTA}/:::/    / \:::\    \    /::::::\    \   _____   /:::/____/   \:::\____\   ___\:::\   \:::\    \        /::::::\    \  
 {Fore.MAGENTA}/:::/    /   \:::\ ___\  /:::/\:::\    \ /\    \ |:::|    |     |:::|    | /\   \:::\   \:::\    \      /:::/\:::\    \ 
{Fore.MAGENTA}/:::/____/  ___\:::|    |/:::/  \:::\    /::\____\|:::|____|     |:::|    |/::\   \:::\   \:::\____\    /:::/  \:::\____\
{Fore.CYAN}\:::\    \ /\  /:::|____|\::/    \:::\  /:::/    / \:::\    \   /:::/    / \:::\   \:::\   \::/    /   /:::/    \::/    /
 {Fore.CYAN}\:::\    /::\ \::/    /  \/____/ \:::\/:::/    /   \:::\    \ /:::/    /   \:::\   \:::\   \/____/   /:::/    / \/____/ 
  {Fore.CYAN}\:::\   \:::\ \/____/            \::::::/    /     \:::\    /:::/    /     \:::\   \:::\    \      /:::/    /          
   {Fore.CYAN}\:::\   \:::\____\               \::::/    /       \:::\__/:::/    /       \:::\   \:::\____\    /:::/    /           
    {Fore.CYAN}\:::\  /:::/    /               /:::/    /         \::::::::/    /         \:::\  /:::/    /    \::/    /            
     {Fore.CYAN}\:::\/:::/    /               /:::/    /           \::::::/    /           \:::\/:::/    /      \/____/             
      {Fore.CYAN}\::::::/    /               /:::/    /             \::::/    /             \::::::/    /                           
       {Fore.CYAN}\::::/    /               /:::/    /               \::/____/               \::::/    /                            
        {Fore.CYAN}\::/____/                \::/    /                 ~~                      \::/    /                             
                                  {Fore.CYAN}\/____/                                           \/____/                              
{Style.RESET_ALL}
"""

SUBTITLE = f"{Fore.LIGHTCYAN_EX}{Style.BRIGHT}             ~ GHOST CRACKER V1 ~             {Style.RESET_ALL}"

# Futuristic border separators
SEPARATOR = f"{Fore.BLUE}{Style.BRIGHT}" + "═" * 72 + f"{Style.RESET_ALL}"

# Animated spinner (shown during waits)
spinner_cycle = itertools.cycle([Fore.CYAN + s + Style.RESET_ALL for s in "◐◓◑◒"])

def animated_prompt(prompt, duration=2):
    sys.stdout.write("\n")
    end_time = time.time() + duration
    while time.time() < end_time:
        spinner = next(spinner_cycle)
        sys.stdout.write(f"\r{Fore.LIGHTMAGENTA_EX}{Style.BRIGHT}{prompt} {spinner}")
        sys.stdout.flush()
        time.sleep(0.08)
    sys.stdout.write("\r" + " " * (len(prompt) + 4) + "\r")

def wait_for_key(prompt="Press ENTER to launch", art=True):
    if art:
        print(HEADER_ART)
        print(SUBTITLE)
        print(SEPARATOR)
        print()
    animated_prompt(prompt, duration=2.5)
    input(f"{Fore.GREEN}{Style.BRIGHT}\n{prompt}{Style.RESET_ALL}\n")

def exit_animation():
    # Crypto "fade out" effect
    for i in range(5):
        sys.stdout.write(Fore.GREEN + Style.BRIGHT + "Disconnecting from chain" + "." * i + "\r")
        sys.stdout.flush()
        time.sleep(0.33)
    sys.stdout.write(" " * 40 + "\r")
    print(f"{Fore.LIGHTBLACK_EX}{Style.BRIGHT}[Session Ended]{Style.RESET_ALL}")

def clear_terminal():
    os.system("cls" if os.name == "nt" else "clear")

if __name__ == "__main__":
    clear_terminal()
    wait_for_key(">>> Press ENTER to Start Checking Wallets <<<", art=True)
    time.sleep(0.2)
    print(SEPARATOR)
    print(f"{Fore.LIGHTGREEN_EX}{Style.BRIGHT}Booting Secure Crypto Wallet Checker ...{Style.RESET_ALL}")
    animated_prompt("Initializing crypto-sandbox", duration=1.7)
    print(SEPARATOR)
    import main
    app = main.MainApplicationCLI()
    app.work()
    print(SEPARATOR)
    wait_for_key(">>> Press ENTER to exit <<<", art=False)
    exit_animation()