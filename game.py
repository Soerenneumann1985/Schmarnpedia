import random
import textwrap

from ai import hole_geschichten
from api_von_wikipedia import hole_artikel

from ai import hole_geschichten
from api_von_wikipedia import hole_artikel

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


# # TODO: kommt später von Patrick aus ai.py
# # Die KI macht aus artikel["artikeltext"] zwei kurze Anzeigefassungen:
# # eine echte und eine frei erfundene. Nur die beiden werden angezeigt.
# # Beide müssen gleich schräg klingen, sonst ist das Raten zu einfach.
# def hole_geschichten1(artikel):
#     print(artikel)
#     geschichten = {}
#     geschichten["echt"] = "Echte-Geschichte-Anzeigefassung - Dieser Text wird angezeigt."
#     geschichten["luege"] = "Lügen-Geschichte-Anzeigefassung - Dieser Text wird angezeigt."
#     return geschichten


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

    print()
    print("Suche einen Artikel aus", kategorie, "...")

    try:
        artikel_liste = hole_artikel(kategorie, anzahl=1)
    except Exception:
        artikel_liste = []

    # print("artikel_liste:", artikel_liste)

    if len(artikel_liste) == 0:
        print("Zu dieser Kategorie wurde kein Artikel gefunden.")
        return None

    # Wir haben nur einen Artikel angefragt, also nehmen wir den ersten
    artikel = artikel_liste[0]

    geschichten = hole_geschichten(artikel)

    # Der Zufall entscheidet, welche Geschichte zuerst angezeigt wird
    if random.randint(1, 2) == 1:
        erste = geschichten["echt"]
        zweite = geschichten["luege"]
        echte = 1
    else:
        erste = geschichten["luege"]
        zweite = geschichten["echt"]
        echte = 2

    print()
    print("--- Geschichte 1 ---")
    print(textwrap.fill(erste, width=70))
    print()
    print("--- Geschichte 2 ---")
    print(textwrap.fill(zweite, width=70))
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
