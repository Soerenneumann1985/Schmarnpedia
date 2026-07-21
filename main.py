import os
from ai import erstellte_geschichte
from api_von_wikipedia import get_random_titles
from game import runde_spielen

# ANSI-Farbcodes (auf Windows 11 im Terminal aktivieren)
os.system("")

CYAN = "\033[96m"
GELB = "\033[93m"
GRUEN = "\033[92m"
FETT = "\033[1m"
RESET = "\033[0m"


def show_menu():
    breite = 40

    zeilen = [
        FETT + GELB + "MENUE".center(breite) + RESET,
        "",
        "1 - Eine lustige Geschichte generieren",
        "2 - Fake or Real Ratespiel",
        "3 - Beenden",
    ]

    for zeile in zeilen:
        print(zeile)

    return input(GRUEN + "Bitte wählen Sie eine Option aus: " + RESET)


def welcome():
    print(FETT + CYAN + "Herzlich Willkommen bei Schmarnpedia" + RESET)


def modus_geschichte1():

    print(GELB + "Erstelle Geschichte..." + RESET)

    topics = get_random_titles(5)

    if len(topics) < 5:
        return "Zu wenige Wikipedia-Artikel gefunden."

    geschichte = erstellte_geschichte(topics)

    return geschichte

def modus_ratespiel():
    print(GELB + "Modus Ratespiel" + RESET)
    return runde_spielen()


def main():
    welcome()
    while True:
        eingabe = show_menu()
        if eingabe == "1":
            print(modus_geschichte1())
        elif eingabe == "2":
            modus_ratespiel()
        elif eingabe == "3":
            print(CYAN + "Auf Wiedersehen!" + RESET)
            break
        else:
            print("\033[91mUngültige Eingabe, bitte erneut versuchen.\033[0m")


if __name__ == '__main__':
    main()


