from utilities.clear_console import clear_console


def label_print(text: str, size: int)-> None:
    clear_console()
    print("+" + ("-" * size), end="+\n")
    print("|" + f"{text}".upper().center(size, ' ') + '|')
    print("+" + ("-" * size), end="+\n")