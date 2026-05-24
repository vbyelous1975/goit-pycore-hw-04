import sys
from pathlib import Path
from colorama import Fore, Style

def print_directory(path, indent = ""):

    for item in sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name.lower())):

        if item.name in [".git", "__pychache__"]:
            continue
        
        if item.is_dir():
            print(indent + Fore.BLUE + item.name + "/" + Style.RESET_ALL)
            print_directory(item, indent + "    ")
        else:
            print(indent + Fore.GREEN + item.name + Style.RESET_ALL)

path = Path(sys.argv[1])


if not path.exists():
    print("Path doesn't exist")
elif not path.is_dir():
    print("This is not directory")
else:
    print_directory(path)
