import threading
import time


GELB = "\033[93m"
RESET = "\033[0m"


aktiv = False


def ladebalken(text="Bitte warten..."):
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
    global aktiv

    aktiv = True

    thread = threading.Thread(
        target=ladebalken,
        args=(text,)
    )
    thread.start()

    return thread


def stoppen():
    global aktiv
    aktiv = False