import requests
import wikipediaapi

# Gemeinsame Konfiguration
USER_AGENT = "MeineApp/1.0 (email@example.com)"
LANGUAGE = "de"
MIN_LAENGE = 200  # Mindestlänge für akzeptierte Artikel

wiki = wikipediaapi.Wikipedia(
    user_agent=USER_AGENT,
    language=LANGUAGE
)


def get_random_titles(anzahl: int = 1) -> list[str]:
    """
    Gibt eine Liste zufälliger Wikipedia-Artikeltitel zurück.

    :param anzahl: Anzahl der gewünschten Titel (max. 500 pro Anfrage laut API)
    :return: Liste mit Artikeltiteln
    """
    if anzahl < 1:
        raise ValueError("Anzahl muss mindestens 1 sein.")
    if anzahl > 500:
        raise ValueError("Die MediaWiki API erlaubt maximal 500 Titel pro Anfrage.")

    url = f"https://{LANGUAGE}.wikipedia.org/w/api.php"
    params = {
        "action": "query",
        "list": "random",
        "rnnamespace": 0,      # nur "echte" Artikel, keine Kategorien/Diskussionen etc.
        "rnlimit": anzahl,
        "format": "json"
    }
    headers = {"User-Agent": USER_AGENT}

    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    data = response.json()

    titel_liste = [seite["title"] for seite in data["query"]["random"]]
    return titel_liste


def get_random_titles_with_summaries(anzahl: int = 1) -> dict[str, str]:
    """
    Gibt ein Dictionary zufälliger Artikeltitel mit ihren Summaries zurück.

    :param anzahl: Anzahl der gewünschten Titel
    :return: Dictionary {titel: summary}
    """
    titel_liste = get_random_titles(anzahl)
    ergebnis = {}

    for titel in titel_liste:
        page = wiki.page(titel)
        if page.exists():
            ergebnis[titel] = page.summary
        else:
            # Kann in Ausnahmefällen passieren (z. B. Redirect-Sonderfälle)
            ergebnis[titel] = "(Keine Summary verfügbar)"

    return ergebnis


def get_article(titel: str) -> str | None:
    """
    Gibt den Artikeltext zu einem gegebenen Titel zurück, sofern er existiert
    und mindestens MIN_LAENGE Zeichen hat.

    :param titel: Der gesuchte Artikeltitel
    :return: Artikeltext, oder None falls nicht gefunden/zu kurz
    """
    page = wiki.page(titel)

    if not page.exists():
        print(f"Kein Artikel mit dem Titel '{titel}' gefunden.")
        return None

    if len(page.text) < MIN_LAENGE:
        print(f"Artikel '{titel}' ist zu kurz ({len(page.text)} Zeichen, "
              f"mindestens {MIN_LAENGE} erforderlich).")
        return None

    return page.text


def get_article_mit_eingabeschleife() -> str:
    """
    Fragt so lange nach einem Titel, bis ein gültiger, ausreichend langer
    Artikel gefunden wurde.

    :return: Artikeltext des akzeptierten Artikels
    """
    while True:
        user_eingabe = input("Nach welchem Artikel suchst du? ")
        artikeltext = get_article(user_eingabe)

        if artikeltext is not None:
            return artikeltext

        print("Bitte gib einen anderen Titel ein.\n")


# --- Beispielnutzung ---
if __name__ == "__main__":
    # Funktion 1: 5 zufällige Titel + Summaries als Dictionary
    zufalls_dict = get_random_titles_with_summaries(5)

    print("Zufällige Titel:")
    for titel in zufalls_dict:
        print(f"- {titel}")

    print("\nDictionary mit Summaries:")
    for titel, summary in zufalls_dict.items():
        print(f"\n{titel}:")
        print(f"  {summary[:150]}...")

    print()

    # Funktion 2: Artikel-Suche mit Mindestlängen-Check und Eingabeschleife
    artikeltext = get_article_mit_eingabeschleife()
    print(f"\nArtikel akzeptiert! Erste 500 Zeichen:\n{artikeltext[:500]}...")