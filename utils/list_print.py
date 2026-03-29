from enums.config import Config

def list_print(lst, width=Config.LABELE_SIZE.value):
    for item in lst:
        for line in str(item).split("\n"):
            print("|" + line.center(width) + "|")
        print("|" + "-".center(width) + "|")

    print("+" + "-" * width + "+")