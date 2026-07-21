import random
import requests
import wikipediaapi

# Gemeinsame Konfiguration
USER_AGENT = "MeineApp/1.0 (email@example.com)"
LANGUAGE = "de"
MIN_LAENGE = 200

wiki = wikipediaapi.Wikipedia(
    user_agent=USER_AGENT,
    language=LANGUAGE
)


def get_category_members(kategorie: str) -> tuple[list[str], list[str]]:
    """
    Holt für EINE Kategorie die enthaltenen Artikel und Unterkategorien.

    :param kategorie: Kategoriename inkl. Namespace, z. B. "Kategorie:Physik"
    :return: (artikel_titel, unterkategorie_titel)
    """
    url = f"https://{LANGUAGE}.wikipedia.org/w/api.php"
    headers = {"User-Agent": USER_AGENT}

    artikel = []
    unterkategorien = []
    cmcontinue = None

    while True:
        params = {
            "action": "query",
            "list": "categorymembers",
            "cmtitle": kategorie,
            "cmlimit": "500",
            "cmtype": "page|subcat",
            "format": "json"
        }
        if cmcontinue:
            params["cmcontinue"] = cmcontinue

        response = requests.get(url, params=params, headers=headers)
        response.raise_for_status()
        data = response.json()

        for member in data.get("query", {}).get("categorymembers", []):
            if member["ns"] == 14:  # Namespace 14 = Kategorie
                unterkategorien.append(member["title"])
            elif member["ns"] == 0:  # Namespace 0 = regulärer Artikel
                artikel.append(member["title"])

        if "continue" in data:
            cmcontinue = data["continue"]["cmcontinue"]
        else:
            break

    return artikel, unterkategorien


def get_all_articles_in_category(kategorie: str, max_tiefe: int = 1) -> list[str]:
    """
    Sammelt alle Artikel einer Kategorie inkl. Unterkategorien (bis max_tiefe).

    :param kategorie: Kategoriename, z. B. "Physik" oder "Kategorie:Physik"
    :param max_tiefe: Wie viele Ebenen an Unterkategorien einbezogen werden
    :return: Liste aller gefundenen Artikeltitel (dedupliziert)
    """
    if not kategorie.startswith("Kategorie:"):
        kategorie = f"Kategorie:{kategorie}"

    alle_artikel = set()
    besuchte_kategorien = set()
    zu_besuchen = [(kategorie, 0)]  # (Kategoriename, aktuelle Tiefe)

    while zu_besuchen:
        aktuelle_kategorie, tiefe = zu_besuchen.pop()

        if aktuelle_kategorie in besuchte_kategorien:
            continue
        besuchte_kategorien.add(aktuelle_kategorie)

        artikel, unterkategorien = get_category_members(aktuelle_kategorie)
        alle_artikel.update(artikel)

        if tiefe < max_tiefe:
            for uk in unterkategorien:
                zu_besuchen.append((uk, tiefe + 1))

    return list(alle_artikel)


def hole_artikel(
    kategorie: str,
    anzahl: int = 1,
    max_tiefe: int = 1
) -> list[dict[str, str]]:
    """
    Wählt zufällige Artikel aus einer Kategorie (inkl. Unterkategorien) aus.
    Es werden nur Artikel mit mindestens MIN_LAENGE Zeichen übernommen.

    :param kategorie: Kategoriename, z. B. "Physik" oder "Kategorie:Physik"
    :param anzahl: Anzahl gewünschter Artikel
    :param max_tiefe: Wie viele Ebenen an Unterkategorien einbezogen werden
    :return: Liste von Dictionaries mit den Keys "titel", "Artikeltext", "url"
    """
    alle_artikel = get_all_articles_in_category(kategorie, max_tiefe)

    if not alle_artikel:
        raise ValueError(f"Keine Artikel in Kategorie '{kategorie}' gefunden.")

    random.shuffle(alle_artikel)

    ergebnis = []
    index = 0

    while len(ergebnis) < anzahl and index < len(alle_artikel):
        titel = alle_artikel[index]
        index += 1

        page = wiki.page(titel)

        if not page.exists():
            continue

        artikeltext = page.text

        if len(artikeltext) < MIN_LAENGE:
            continue

        eintrag = {
            "titel": page.title,
            "artikeltext": artikeltext,   # enthält jetzt den vollständigen Artikeltext
            "url": page.fullurl
        }
        ergebnis.append(eintrag)

    if len(ergebnis) < anzahl:
        print(f"Hinweis: Nur {len(ergebnis)} passende Artikel "
              f"(≥ {MIN_LAENGE} Zeichen) gefunden, statt der gewünschten {anzahl}.")

    return ergebnis


def get_random_categories(anzahl: int = 5) -> list[str]:
    """
    Gibt eine Liste zufälliger Wikipedia-Kategorienamen zurück.

    :param anzahl: Anzahl der gewünschten Kategorien
    :return: Liste mit Kategorienamen als Strings
    """
    if anzahl < 1:
        raise ValueError("Anzahl muss mindestens 1 sein.")
    if anzahl > 500:
        raise ValueError("Die MediaWiki API erlaubt maximal 500 Titel pro Anfrage.")

    url = f"https://{LANGUAGE}.wikipedia.org/w/api.php"
    params = {
        "action": "query",
        "list": "random",
        "rnnamespace": 14,     # Namespace 14 = Kategorien
        "rnlimit": anzahl,
        "format": "json"
    }
    headers = {"User-Agent": USER_AGENT}

    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    data = response.json()

    kategorie_namen = [
        seite["title"].replace("Kategorie:", "", 1)
        for seite in data["query"]["random"]
    ]
    return kategorie_namen


# --- Beispielnutzung ---
if __name__ == "__main__":
    zufalls_kategorien = get_random_categories(5)
    print("Zufällige Kategorien:")
    for k in zufalls_kategorien:
        print(f"- {k}")


# if __name__ == "__main__":
#     kategorie_name = "Biologie"
#     artikel_liste = hole_artikel(kategorie_name, anzahl=1, max_tiefe=1)
#
#     print(f"Zufällige Artikel aus Kategorie '{kategorie_name}':")
#     for eintrag in artikel_liste:
#         print(f"\ntitel: {eintrag['titel']}")
#         print(f"artikeltext: {eintrag['artikeltext'][:150]}...")
#         print(f"url: {eintrag['url']}")