"""Hauptprogramm fuer Schmarnpedia.

Zeigt das Menue an und steuert den Ablauf des Programms
(Geschichte generieren, Ratespiel, Beenden).
"""

import os
import textwrap

from ai import erstellte_geschichte
from api_von_wikipedia import get_random_categories
from game import runde_spielen
from ladebalken import starten, stoppen

# ANSI-Farbcodes (auf Windows 11 im Terminal aktivieren)
os.system("")

CYAN = "\033[96m"
GELB = "\033[93m"
GRUEN = "\033[92m"
FETT = "\033[1m"
RESET = "\033[0m"


def show_menu():
    """Zeigt das Hauptmenue an und gibt die Nutzereingabe zurueck."""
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

    return input(GRUEN + "\nBitte waehlen Sie eine Option aus: " + RESET)


def welcome():
    """Zeigt eine Willkommensnachricht an."""
    print(FETT + CYAN + "Herzlich Willkommen bei Schmarnpedia" + RESET)


def modus_geschichte():
    """Erstellt eine lustige Geschichte und gibt sie formatiert aus."""
    thread = starten("Geschichte wird erstellt...")
    topics = get_random_categories(5)
    topic_block, template_file, geschichte = erstellte_geschichte(topics)

    stoppen()
    thread.join()

    geschichtentyp = (
        str(template_file)
        .replace(".txt", "")
        .replace("prompts-story\\", "")
        .capitalize()
    )

    print(GRUEN + "✓ Geschichte erfolgreich erstellt!\n" + RESET)
    print("Wir erstellen eine lustige Geschichte zu dem Thema:",
          geschichtentyp)
    print("\nVerwendete zufällige Begriffe:")
    print(topic_block)
    print("\nGeschichte:")
    print(textwrap.fill(geschichte, width=70))

    return ""


def modus_ratespiel():
    """Startet eine Runde des Ratespiels."""
    print(GELB + "Modus Ratespiel" + RESET)
    return runde_spielen()


def main():
    """Startet das Hauptprogramm und die Menuesteuerung."""
    welcome()

    while True:
        eingabe = show_menu()

        if eingabe == "1":
            modus_geschichte()
        elif eingabe == "2":
            modus_ratespiel()
        elif eingabe == "3":
            print(CYAN + "Auf Wiedersehen!" + RESET)
            break
        else:
            print("\033[91mUngültige Eingabe, bitte erneut versuchen."
                  "\033[0m")


if __name__ == '__main__':
    main()

