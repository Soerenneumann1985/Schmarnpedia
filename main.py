import os
#from ai import erstelle_geschichte
#from api_von_wikipedia import random_wiki_articels_title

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
        "1 - Eine Geschichte erstellen",
        "2 - Starte das Ratespiel",
        "3 - Beenden",
    ]

    for zeile in zeilen:
        print(zeile)

    return input(GRUEN + "Bitte wählen Sie eine Option aus: " + RESET)


def welcome():
    print(FETT + CYAN + "Herzlich Willkommen bei Schmarnpedia" + RESET)


def modus_geschichte1():

    print(GELB + "Erstelle Geschichte..." + RESET)

    topics = random_wiki_articels_title(5)

    if len(topics) < 5:
        return "Zu wenige Wikipedia-Artikel gefunden."

    geschichte = erstelle_geschichte(topics)

    return geschichte


def main():
    welcome()
    while True:
        eingabe = show_menu()
        if eingabe == "1":
            print(modus_geschichte1())
        elif eingabe == "2":
            print(GELB + "Modus Ratespiel" + RESET)
        elif eingabe == "3":
            print(CYAN + "Auf Wiedersehen!" + RESET)
            break
        else:
            print("\033[91mUngültige Eingabe, bitte erneut versuchen.\033[0m")


if __name__ == '__main__':
    main()


