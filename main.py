import secrets
import string
import os
import sys
import time

class Colors:
    RESET = "\033[0m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BOLD = "\033[1m"
    MAGENTA = "\033[95m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def banner():
    print(f"""{Colors.CYAN}{Colors.BOLD}
██╗  ██╗ █████╗ ██╗  ██╗ █████╗ ██████╗  ██████╗ ████████╗
██║ ██╔╝██╔══██╗██║ ██╔╝██╔══██╗██╔══██╗██╔═══██╗╚══██╔══╝
█████╔╝ ███████║█████╔╝ ███████║██████╔╝██║   ██║   ██║
██╔═██╗ ██╔══██║██╔═██╗ ██╔══██║██╔══██╗██║   ██║   ██║
██║  ██╗██║  ██║██║  ██╗██║  ██║██║  ██║╚██████╔╝   ██║
╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝    ╚═╝
{Colors.RESET}
{Colors.MAGENTA}             USERNAMES MAKER v1.1
{Colors.WHITE}          Universal Username Generator
{Colors.CYAN}========================================================
{Colors.RESET}""")

def ask_integer(label, minimum, maximum):
    while True:
        try:
            value = int(input(f"{Colors.YELLOW}[?] {label}: {Colors.WHITE}"))
            if minimum <= value <= maximum:
                return value
            print(f"{Colors.RED}[!] Enter a value between {minimum} and {maximum}.{Colors.RESET}")
        except ValueError:
            print(f"{Colors.RED}[!] Invalid number.{Colors.RESET}")

def generate_username(length):
    first = secrets.choice(string.ascii_lowercase)
    remaining = ''.join(
        secrets.choice(string.ascii_lowercase + string.digits)
        for _ in range(length - 1)
    )
    return first + remaining

def generate_usernames(min_length, max_length, amount):
    usernames = set()

    while len(usernames) < amount:
        length = secrets.randbelow(max_length - min_length + 1) + min_length
        usernames.add(generate_username(length))

    return list(usernames)

def save_usernames(usernames, filename):
    with open(filename, "w", encoding="utf-8") as file:
        file.write("\n".join(usernames))
        file.write("\n")

def main():
    clear()
    banner()

    print(f"{Colors.GREEN}[+] Configure your generation{Colors.RESET}\n")

    while True:
        try:
            lengths = input(
                f"{Colors.YELLOW}[?] Username length range (e.g. 3 7): {Colors.WHITE}"
            ).split()

            if len(lengths) != 2:
                raise ValueError

            min_length, max_length = map(int, lengths)

            if not (3 <= min_length <= max_length <= 20):
                raise ValueError

            break

        except ValueError:
            print(f"{Colors.RED}[!] Enter a valid range between 3 and 20.{Colors.RESET}")

    amount = ask_integer("Number of usernames", 1, 10000000)

    filename = input(
        f"{Colors.YELLOW}[?] Output filename [usernames.txt]: {Colors.WHITE}"
    ).strip()

    if not filename:
        filename = "usernames.txt"

    if not filename.lower().endswith(".txt"):
        filename += ".txt"

    print(f"\n{Colors.CYAN}[+] Generating usernames...{Colors.RESET}")

    start = time.time()
    usernames = generate_usernames(min_length, max_length, amount)
    elapsed = time.time() - start

    save_usernames(usernames, filename)

    print(f"\n{Colors.GREEN}{Colors.BOLD}========== GENERATION COMPLETE =========={Colors.RESET}")
    print(f"{Colors.CYAN}[+] Generated  : {Colors.WHITE}{len(usernames)}")
    print(f"{Colors.CYAN}[+] Length     : {Colors.WHITE}{min_length}-{max_length}")
    print(f"{Colors.CYAN}[+] Unique     : {Colors.WHITE}100%")
    print(f"{Colors.CYAN}[+] Time       : {Colors.WHITE}{elapsed:.4f}s")
    print(f"{Colors.CYAN}[+] Saved to   : {Colors.GREEN}{os.path.abspath(filename)}")

    print(f"\n{Colors.MAGENTA}========== PREVIEW =========={Colors.RESET}")

    for username in usernames[:15]:
        print(f"{Colors.GREEN}  + {username}{Colors.RESET}")

    if len(usernames) > 15:
        print(f"{Colors.YELLOW}  ... and {len(usernames) - 15} more{Colors.RESET}")

    print(f"\n{Colors.CYAN}========================================{Colors.RESET}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.RED}[!] Operation cancelled.{Colors.RESET}")
        sys.exit(0)