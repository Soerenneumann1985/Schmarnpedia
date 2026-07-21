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
# Anzeigefassung wird zur Anzeige im Frontend verwendet.
# Die Anzeigefassung, das ist eine kürzere Fassung als der Volltext z.b. 100 Worte
# Wir brauchen den Volltext, damit die Lügengeschichte genügend Material hat.
def hole_artikel(kategorie):
    artikel = {}
    artikel["titel"] = "Beispielartikel aus " + kategorie
    artikel["anzeigefassung"] = "Echte-Geschichte-Anzeigefassung - Dieser Text im Frontend angezeigt."
    artikel["volltext"] = "Längerer Artikeltext, aus dem die KI die Geschichten baut."
    artikel["url"] = "https://de.wikipedia.org"
    return artikel


# TODO: kommt später von Patrick aus ai.py
# Aus dem Volltext aus hole_artikel soll die Lügengeschichte gebildet werden.
# Angezeigt wird die Anzeigefassung, das ist eine kürzere Fassung.
def hole_luegengeschichte(artikel):
    luege = {}
    luege["titel"] = artikel["titel"]
    luege["anzeigefassung"] = "Lügen-Geschichte-Anzeigefassung - Dieser Text im Frontend angezeigt."
    luege["url"] = artikel["url"]
    return luege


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
        return None

    luege = hole_luegengeschichte(artikel)

    # Der Zufall entscheidet, welche Geschichte zuerst angezeigt wird
    if random.randint(1, 2) == 1:
        erste = artikel["anzeigefassung"]
        zweite = luege["anzeigefassung"]
        echte = 1
    else:
        erste = luege["anzeigefassung"]
        zweite = artikel["anzeigefassung"]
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
        print("Richtig gewusst! - Du bist The Brain!!")
        richtig = True
    else:
        print("Leider falsch. Echt war Geschichte", echte)
        richtig = False

    print("Der Artikel war:", artikel["titel"])
    print(artikel["url"])

    return richtig


def nochmal_spielen():
    while True:
        print()
        eingabe = input("Noch eine Runde? (j/n): ")
        if eingabe == "j":
            return True
        if eingabe == "n":
            return False
        print("Bitte j oder n eingeben.")


def bewertung_ausgeben(richtig_gesamt, falsch_gesamt):
    if richtig_gesamt + falsch_gesamt == 0:
        print("Keine Runde gespielt, also auch keine Bewertung.")
    elif falsch_gesamt == 3:
        print("Dreimal daneben, damit ist das Spiel für dich vorbei!")
        print("Geh erstmal zurück in die Schule")
        print("und komm wieder, wenn du es mit den Brains aufnehmen kannst ;-)")
    elif falsch_gesamt == 0:
        print("Du bist The Brain, der Master des Wissens!")
        print("Dir macht man nichts vor.")
    elif richtig_gesamt == falsch_gesamt:
        print("Durchschnittlich gut.")
        print("Du solltest noch ein bisschen üben.")
    elif richtig_gesamt > falsch_gesamt:
        print("Mehr richtig als falsch, das kann sich sehen lassen.")
        print("Bis zum Master des Wissens ist es aber noch ein Stück.")
    else:
        print("Mehr daneben als getroffen.")
        print("Da geht noch was, probier es gleich nochmal.")


def spiel_starten():
    richtig_gesamt = 0
    falsch_gesamt = 0

    while True:
        ergebnis = runde_spielen()

        # None heißt: es gab keinen Artikel, die Runde zählt nicht
        if ergebnis == True:
            richtig_gesamt = richtig_gesamt + 1
        elif ergebnis == False:
            falsch_gesamt = falsch_gesamt + 1

        # Looser! Nach drei Fehlern ist Schluss.
        if falsch_gesamt == 3:
            break

        if nochmal_spielen() == False:
            break

        print()
        print("Punktestand: ", richtig_gesamt, "richtig,", falsch_gesamt, "falsch")
        print()

    print()
    print("----- Endstand -----")
    print("Gespielte Runden:", richtig_gesamt + falsch_gesamt)
    print("Richtig:", richtig_gesamt)
    print("Falsch:", falsch_gesamt)
    print()
    bewertung_ausgeben(richtig_gesamt, falsch_gesamt)


if __name__ == '__main__':
    spiel_starten()
