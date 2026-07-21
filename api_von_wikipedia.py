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


def _get_category_members(kategorie: str) -> tuple[list[str], list[str]]:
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

        artikel, unterkategorien = _get_category_members(aktuelle_kategorie)
        alle_artikel.update(artikel)

        if tiefe < max_tiefe:
            for uk in unterkategorien:
                zu_besuchen.append((uk, tiefe + 1))

    return list(alle_artikel)


def get_random_articles_from_category(
    kategorie: str,
    anzahl: int = 1,
    max_tiefe: int = 1
) -> list[dict[str, str]]:
    """
    Wählt zufällige Artikel aus einer Kategorie (inkl. Unterkategorien) aus.

    :param kategorie: Kategoriename, z. B. "Physik" oder "Kategorie:Physik"
    :param anzahl: Anzahl gewünschter Artikel
    :param max_tiefe: Wie viele Ebenen an Unterkategorien einbezogen werden
    :return: Liste von Dictionaries mit den Keys "titel", "Zusammenfassung", "url"
    """
    alle_artikel = get_all_articles_in_category(kategorie, max_tiefe)

    if not alle_artikel:
        raise ValueError(f"Keine Artikel in Kategorie '{kategorie}' gefunden.")

    if anzahl > len(alle_artikel):
        print(f"Hinweis: Nur {len(alle_artikel)} Artikel verfügbar, "
              f"gebe alle statt {anzahl} zurück.")
        anzahl = len(alle_artikel)

    ausgewaehlte_titel = random.sample(alle_artikel, anzahl)
    ergebnis = []

    for titel in ausgewaehlte_titel:
        page = wiki.page(titel)
        if page.exists():
            eintrag = {
                "Titel": page.title,
                "Zusammenfassung": page.summary,
                "url": page.fullurl
            }
        else:
            eintrag = {
                "Titel": titel,
                "Zusammenfassung": "(Keine Zusammenfassung verfügbar)",
                "url": "(Keine URL verfügbar)"
            }
        ergebnis.append(eintrag)

    return ergebnis


# --- Beispielnutzung ---
if __name__ == "__main__":
    kategorie_name = "Physik"
    artikel_liste = get_random_articles_from_category(kategorie_name, anzahl=1, max_tiefe=1)

    print(f"Zufällige Artikel aus Kategorie '{kategorie_name}':")
    for eintrag in artikel_liste:
        print(f"\nTitel: {eintrag['Titel']}")
        print(f"Zusammenfassung: {eintrag['Zusammenfassung'][:150]}...")
        print(f"url: {eintrag['url']}")
