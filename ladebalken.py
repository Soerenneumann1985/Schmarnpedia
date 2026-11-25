"""
Ladebalken für die Wartezeit.

Zeigt in der Konsole einen laufenden Balken an, während im Hintergrund
etwas dauert (zum Beispiel das Holen eines Artikels). Der Balken läuft in
einem eigenen Thread, damit das Hauptprogramm weiterarbeiten kann.

Ablauf: mit starten() den Balken anwerfen, danach die eigentliche Arbeit
erledigen, dann stoppen() aufrufen und mit thread.join() abwarten, bis der
Balken die Zeile aufgeräumt hat.
"""

import threading
import time


GELB = "\033[93m"
RESET = "\033[0m"


# Schalter für den Thread: solange True, läuft der Balken weiter
aktiv = False


def ladebalken(text="Bitte warten..."):
    """
    Zeichnet den Balken so lange, bis aktiv auf False gesetzt wird.

    Diese Funktion läuft im Hintergrund-Thread und wird nicht direkt
    aufgerufen, sondern von starten() gestartet. Am Ende wird die Zeile
    wieder sauber geleert.

    :param text: Text, der links neben dem Balken steht
    """
    global aktiv

    breite = 30
    fuellung = 0

    while aktiv:
        balken = "█" * fuellung + " " * (breite - fuellung)

        print(f"\r{GELB}{text} [{balken}]{RESET}",
              end="", flush=True)

        fuellung += 1

        if fuellung > breite:
            fuellung = 0

        time.sleep(0.08)

    # Zeile sauber löschen
    print("\r" + " " * 80 + "\r", end="")


def starten(text="Bitte warten..."):
    """
    Startet den Ladebalken in einem eigenen Thread.

    :param text: Text, der links neben dem Balken steht
    :return: der gestartete Thread, für das spätere thread.join()
    """
    global aktiv

    aktiv = True

    thread = threading.Thread(
        target=ladebalken,
        args=(text,)
    )
    thread.start()

    return thread


def stoppen():
    """
    Stoppt den Ladebalken.

    Setzt nur den Schalter auf False. Der Thread merkt das beim nächsten
    Durchlauf und beendet sich dann selbst.
    """
    global aktiv
    aktiv = False
