from ladebalken import starten, stoppen
import os
import textwrap
from ai import erstellte_geschichte
from api_von_wikipedia import hole_artikel, get_random_categories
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
        "",
        FETT + GELB + "═" * breite + RESET,
        FETT + GELB + "MENUE".center(breite) + RESET,
        FETT + GELB + "═" * breite + RESET,
        "",
        CYAN + "1" + RESET + " - Eine lustige Geschichte generieren",
        CYAN + "2" + RESET + " - Fake or Real Bildungskompetenz",
        CYAN + "3" + RESET + " - Beenden",
    ]

    for zeile in zeilen:
        print(zeile)

    return input(GRUEN + "\nBitte wählen Sie eine Option aus: " + RESET)


def welcome():
    print(FETT + CYAN + "Herzlich Willkommen bei Schmarnpedia" + RESET)


def modus_geschichte1():

    thread = starten("Geschichte wird erstellt...")

    topics = get_random_categories(5)


    topic_block, template_file, geschichte = erstellte_geschichte(topics)


    stoppen()
    thread.join()
    print(GRUEN + "✓ Geschichte erfolgreich erstellt!\n" + RESET)
    print("\nWir erstellen eine lustige Geschichte zu dem Thema: ", str(template_file).replace(".txt", "").replace("prompts-story\\", "").capitalize())
    print("\nVerwendete zufällige Begriffe: ")
    print(topic_block)
    print("\nGeschichte:")
    print(textwrap.fill(geschichte, width=70))



    return ""
def modus_ratespiel():
    print(GELB + "Modus Ratespiel" + RESET)
    return runde_spielen()


def main():
    welcome()
    while True:
        eingabe = show_menu()
        if eingabe == "1":
            modus_geschichte1()

        elif eingabe == "2":
            modus_ratespiel()
        elif eingabe == "3":
            print(CYAN + "Auf Wiedersehen!" + RESET)
            break
        else:
            print("\033[91mUngültige Eingabe, bitte erneut versuchen.\033[0m")


if __name__ == '__main__':
    main()


