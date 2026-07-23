"""
Schmarnpedia - das Spiel.

Der Spieler wählt eine Kategorie, dazu wird ein zufälliger Wikipedia-Artikel
geholt. Aus dem Artikel entstehen zwei Geschichten: eine echte und eine
erfundene. Der Spieler muss erraten, welche die echte ist.
Nach drei Fehlern ist das Spiel vorbei.
"""

import random
import textwrap

from ladebalken import starten, stoppen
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


def kategorie_waehlen():
    """
    Zeigt die Kategorien nummeriert an und fragt nach einer Zahl.

    Es wird so lange gefragt, bis eine gültige Zahl eingegeben wurde.

    :return: Name der gewählten Kategorie
    """
    print()
    print("Wähle eine Kategorie:")
    print()

    nummer = 1
    for kategorie in KATEGORIEN:
        print(nummer, "-", kategorie)
        nummer = nummer + 1

    print()
    while True:
        eingabe = input("Deine Wahl (Zahl): ")
        if eingabe.isdigit():
            zahl = int(eingabe)
            if zahl >= 1 and zahl <= len(KATEGORIEN):
                return KATEGORIEN[zahl - 1]
        print("Ungültige Eingabe, bitte eine Zahl aus der Liste.")


def runde_spielen():
    """
    Spielt eine komplette Runde: Kategorie wählen, Artikel holen,
    zwei Geschichten anzeigen und den Tipp des Spielers auswerten.

    :return: True bei richtigem Tipp, False bei falschem Tipp,
             None wenn kein Artikel gefunden wurde (Runde zählt nicht)
    """
    kategorie = kategorie_waehlen()

    print()
    thread = starten("Suche einen Artikel aus " + kategorie + "...")
    try:
        artikel_liste = hole_artikel(kategorie, anzahl=1)
    except Exception:
        artikel_liste = []

    stoppen()
    thread.join()

    if len(artikel_liste) == 0:
        print("Zu dieser Kategorie wurde kein Artikel gefunden.")
        return None

    artikel = artikel_liste[0]
    thread = starten("Erstelle Geschichte: " + artikel["titel"] + "...")
    geschichten = hole_geschichten(artikel)
    stoppen()
    thread.join()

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
    """
    Fragt, ob noch eine Runde gespielt werden soll.

    Es wird so lange gefragt, bis "j" oder "n" eingegeben wurde.

    :return: True bei "j", False bei "n"
    """
    while True:
        print()
        eingabe = input("Noch eine Runde? (j/n): ")
        if eingabe == "j":
            return True
        if eingabe == "n":
            return False
        print("Bitte j oder n eingeben.")


def bewertung_ausgeben(richtig_gesamt, falsch_gesamt):
    """
    Gibt einen Schlusskommentar passend zum Ergebnis aus.

    :param richtig_gesamt: Anzahl der richtigen Tipps
    :param falsch_gesamt: Anzahl der falschen Tipps
    """
    if richtig_gesamt + falsch_gesamt == 0:
        print("Keine Runde gespielt, also auch keine Bewertung.")
    elif falsch_gesamt == 3:
        print("Dreimal daneben, damit ist das Spiel für dich vorbei!")
        print("Geh erstmal zurück in die Schule")
        print("und komm wieder, wenn du es mit den Brains "
              "aufnehmen kannst ;-)")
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
    """
    Hauptschleife des Spiels.

    Spielt Runde für Runde, zählt richtige und falsche Tipps mit und
    gibt am Ende den Endstand samt Bewertung aus.
    """
    richtig_gesamt = 0
    falsch_gesamt = 0

    while True:
        ergebnis = runde_spielen()

        # None heißt: es gab keinen Artikel, die Runde zählt nicht
        if ergebnis is True:
            richtig_gesamt = richtig_gesamt + 1
        elif ergebnis is False:
            falsch_gesamt = falsch_gesamt + 1

        # Looser! Nach drei Fehlern ist Schluss.
        if falsch_gesamt == 3:
            break

        if nochmal_spielen() is False:
            break

        print()
        print("Punktestand: ", richtig_gesamt, "richtig,",
              falsch_gesamt, "falsch")
        print()

    print()
    print("----- Endstand -----")
    print("Gespielte Runden:", richtig_gesamt + falsch_gesamt)
    print("Richtig:", richtig_gesamt)
    print("Falsch:", falsch_gesamt)
    print()
    bewertung_ausgeben(richtig_gesamt, falsch_gesamt)


if __name__ == "__main__":
    spiel_starten()
