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
    """Holt für EINE Kategorie die enthaltenen Artikel und Unterkategorien."""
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
            if member["ns"] == 14:
                unterkategorien.append(member["title"])
            elif member["ns"] == 0:
                artikel.append(member["title"])

        if "continue" in data:
            cmcontinue = data["continue"]["cmcontinue"]
        else:
            break

    return artikel, unterkategorien


def get_all_articles_in_category(kategorie: str, max_tiefe: int = 1) -> list[str]:
    """Sammelt alle Artikel einer Kategorie inkl. Unterkategorien (bis max_tiefe)."""
    if not kategorie.startswith("Kategorie:"):
        kategorie = f"Kategorie:{kategorie}"

    alle_artikel = set()
    besuchte_kategorien = set()
    zu_besuchen = [(kategorie, 0)]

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

    :return: Liste von Dictionaries mit den Keys "titel", "artikeltext", "url"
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

        ergebnis.append({
            "titel": page.title,
            "artikeltext": artikeltext,
            "url": page.fullurl
        })

    if len(ergebnis) < anzahl:
        print(f"Hinweis: Nur {len(ergebnis)} passende Artikel "
              f"(≥ {MIN_LAENGE} Zeichen) gefunden, statt der gewünschten {anzahl}.")

    return ergebnis


def get_random_categories(anzahl: int = 1) -> list[str]:
    """Gibt eine Liste zufälliger Wikipedia-Kategorienamen zurück."""
    url = f"https://{LANGUAGE}.wikipedia.org/w/api.php"
    params = {
        "action": "query",
        "list": "random",
        "rnnamespace": 14,
        "rnlimit": anzahl,
        "format": "json"
    }
    headers = {"User-Agent": USER_AGENT}

    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    data = response.json()

    return [seite["title"].replace("Kategorie:", "", 1) for seite in data["query"]["random"]]


def get_random_titles(anzahl: int = 1, kategorie: str | None = None, max_tiefe: int = 1) -> list[str]:
    """
    Gibt n zufällige Artikeltitel zurück.
    Ohne Kategorie: zufällig aus allen Wikipedia-Artikeln.
    Mit Kategorie: zufällig aus dieser Kategorie (inkl. Unterkategorien).
    """
    if kategorie is None:
        url = f"https://{LANGUAGE}.wikipedia.org/w/api.php"
        params = {
            "action": "query",
            "list": "random",
            "rnnamespace": 0,
            "rnlimit": anzahl,
            "format": "json"
        }
        headers = {"User-Agent": USER_AGENT}

        response = requests.get(url, params=params, headers=headers)
        response.raise_for_status()
        data = response.json()

        return [seite["title"] for seite in data["query"]["random"]]

    alle_artikel = get_all_articles_in_category(kategorie, max_tiefe)
    if not alle_artikel:
        raise ValueError(f"Keine Artikel in Kategorie '{kategorie}' gefunden.")

    anzahl = min(anzahl, len(alle_artikel))
    return random.sample(alle_artikel, anzahl)









# --- Beispielnutzung ---

if __name__ == "__main__":

    # --- Beispiel 1: hole_artikel ---
    # 3 zufällige Artikel aus der Kategorie "Physik" (inkl. 1 Ebene Unterkategorien)
    artikel_liste = hole_artikel(kategorie="Physik", anzahl=3, max_tiefe=1)

    print("=== hole_artikel ===")
    for eintrag in artikel_liste:
        print(f"\ntitel: {eintrag['titel']}")
        print(f"artikeltext: {eintrag['artikeltext'][:150]}...")
        print(f"url: {eintrag['url']}")

    print("\n" + "=" * 50 + "\n")

    # --- Beispiel 2: get_random_categories ---
    # 5 komplett zufällige Kategorienamen (ohne Bezug zu einer Startkategorie)
    zufalls_kategorien = get_random_categories(anzahl=3)

    print("=== get_random_categories ===")
    for k in zufalls_kategorien:
        print(f"- {k}")

    print("\n" + "=" * 50 + "\n")

    # --- Beispiel 3: get_random_titles ---

    # 3a) Ohne Kategorie -> zufällige Titel aus allen Wikipedia-Artikeln
    zufalls_titel_global = get_random_titles(anzahl=3)

    print("=== get_random_titles (ohne Kategorie) ===")
    for t in zufalls_titel_global:
        print(f"- {t}")

    print()

    # 3b) Mit Kategorie -> zufällige Titel nur aus dieser Kategorie
    zufalls_titel_kategorie = get_random_titles(anzahl=3, kategorie="Physik", max_tiefe=1)

    print("=== get_random_titles (Kategorie: Physik) ===")
    for t in zufalls_titel_kategorie:
        print(f"- {t}")