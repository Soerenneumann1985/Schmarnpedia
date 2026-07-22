import threading
import time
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

ladebalken_aktiv = False

def ladebalken():
    breite = 30
    fuellung = 0

    while ladebalken_aktiv:
        balken = "█" * fuellung + " " * (breite - fuellung)

        print(f"\r{GELB}Geschichte wird erstellt... [{balken}]{RESET}",
              end="", flush=True)

        fuellung += 1

        if fuellung > breite:
            fuellung = 0

        time.sleep(0.08)

    print("\r" + " " * 80 + "\r", end="")

def show_menu():
    breite = 40

    zeilen = [
        "",
        FETT + GELB + "═" * breite + RESET,
        FETT + GELB + "MENUE".center(breite) + RESET,
        FETT + GELB + "═" * breite + RESET,
        "",
        CYAN + "1" + RESET + " - Eine lustige Geschichte generieren",
        CYAN + "2" + RESET + " - Fake or Real Ratespiel",
        CYAN + "3" + RESET + " - Beenden",
    ]

    for zeile in zeilen:
        print(zeile)

    return input(GRUEN + "Bitte wählen Sie eine Option aus: " + RESET)


def welcome():
    print(FETT + CYAN + "Herzlich Willkommen bei Schmarnpedia" + RESET)


def modus_geschichte1():
    global ladebalken_aktiv

    ladebalken_aktiv = True
    thread = threading.Thread(target=ladebalken)
    thread.start()

    topics = get_random_categories(5)

    if len(topics) < 5:
        ladebalken_aktiv = False
        thread.join()
        return "Zu wenige Wikipedia-Artikel gefunden."

    geschichte = erstellte_geschichte(topics)

    ladebalken_aktiv = False
    thread.join()

    print(GRUEN + "✓ Geschichte erfolgreich erstellt!\n" + RESET)

    print(textwrap.fill(geschichte, width=70))
    print()
    print()

    return geschichte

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


