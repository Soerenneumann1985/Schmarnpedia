import random

KATEGORIEN = [
    "Biologie",
    "Computer",
    "Erfinder",
    "Fernsehen",
    "Film",
    "Kleidung",
    "Musikgenre",
    "Physik",
    "Sport",
    "Technik",
    "Verschwörungstheorie",
]


# TODO: kommt später von Jan aus wiki.py
def hole_artikel(kategorie):
    return {
        "titel": "Beispielartikel aus " + kategorie,
        "zusammenfassung": "Kurzes Intro, wird bei der Auflösung angezeigt.",
        "text": "Längerer Artikeltext, aus dem die KI die Geschichten baut.",
        "url": "https://de.wikipedia.org"
    }


# TODO: kommt später von Patrick aus ai.py
def hole_luegengeschichte(artikel):
    return {
        "wahr": "Die echte Geschichte: " + artikel["text"],
        "falsch": "Die erfundene Geschichte: " + artikel["text"]
    }


def kategorie_waehlen():
    print()
    print("Wähle eine Kategorie:")
    print()

    nummer = 1
    for kategorie in KATEGORIEN:
        print(nummer, "-", kategorie)
        nummer = nummer + 1

    print()
    while True:
        eingabe = input("Deine Wahl: ")
        if eingabe.isdigit():
            zahl = int(eingabe)
            if zahl >= 1 and zahl <= len(KATEGORIEN):
                return KATEGORIEN[zahl - 1]
        print("Ungültige Eingabe, bitte eine Zahl aus der Liste.")


def runde_spielen():
    kategorie = kategorie_waehlen()

    artikel = hole_artikel(kategorie)
    if artikel == None:
        print("Zu dieser Kategorie wurde kein Artikel gefunden.")
        return False

    geschichten = hole_luegengeschichte(artikel)

    # Der Zufall entscheidet, welche Geschichte zuerst angezeigt wird
    if random.randint(1, 2) == 1:
        erste = geschichten["wahr"]
        zweite = geschichten["falsch"]
        echte = 1
    else:
        erste = geschichten["falsch"]
        zweite = geschichten["wahr"]
        echte = 2

    print()
    print("--- Geschichte 1 ---")
    print(erste)
    print()
    print("--- Geschichte 2 ---")
    print(zweite)
    print()

    tipp = input("Welche Geschichte ist echt? (1/2): ")
    while tipp != "1" and tipp != "2":
        tipp = input("Bitte 1 oder 2 eingeben: ")

    print()
    if int(tipp) == echte:
        print("Richtig geraten!")
        richtig = True
    else:
        print("Leider falsch. Echt war Geschichte", echte)
        richtig = False

    print()
    print("Der Artikel war:", artikel["titel"])
    print(artikel["url"])

    return richtig


if __name__ == '__main__':
    runde_spielen()
