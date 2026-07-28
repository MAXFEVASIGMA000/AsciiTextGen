import pyfiglet
from colorama import Fore, Style, init


init()


def main():

    print("""
=========================
      ASCII Banner
=========================
""")

    text = input("Enter text: ")

    print("""
Choose color:

1) Green
2) Cyan
3) Red
4) Yellow
5) White
""")

    choice = input("> ")

    colors = {
        "1": Fore.GREEN,
        "2": Fore.CYAN,
        "3": Fore.RED,
        "4": Fore.YELLOW,
        "5": Fore.WHITE
    }

    color = colors.get(
        choice,
        Fore.WHITE
    )


    banner = pyfiglet.figlet_format(
        text
    )


    print(
        color +
        banner +
        Style.RESET_ALL
    )


    save = input(
        "\nSave to file? (y/n): "
    )


    if save.lower() == "y":

        with open(
            "banner.txt",
            "w"
        ) as file:

            file.write(banner)

        print(
            "✓ Saved as banner.txt"
        )


if __name__ == "__main__":
    main()
