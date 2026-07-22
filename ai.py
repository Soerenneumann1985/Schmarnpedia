import json
import random
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from api_von_wikipedia import get_random_titles

# Lädt die OpenAI-API-Zugangsdaten aus der .env-Datei.
load_dotenv()

client = OpenAI()


def lade_zufalls_prompt(
    ordner_pfad: str = "prompts-story",
) -> tuple[Path, str]:
    """Lädt zufällig ein Prompt-Template aus dem angegebenen Ordner."""

    dateien = list(Path(ordner_pfad).glob("*.txt"))

    if not dateien:
        raise FileNotFoundError(
            f"Keine Textdateien in {ordner_pfad} gefunden!"
        )

    # Wählt zufällig eine Prompt-Datei aus.
    template_file = random.choice(dateien)

    with open(template_file, "r", encoding="utf-8") as f:
        return template_file, f.read()


def generiere_topic_block(topics: list[str]) -> str:
    """Formatiert die Themen für den Prompt."""

    # Entfernt leere oder nur aus Leerzeichen bestehende Einträge.
    gueltige_topics = [
        t.strip() for t in topics
        if t.strip()
    ]

    return "\n".join(
        f"- Thema {i + 1}: {t}"
        for i, t in enumerate(gueltige_topics)
    )


def erstelle_finalen_prompt(prompt_text: str, topic_block: str) -> str:
    """Ersetzt den Platzhalter im Prompt durch die Themenliste."""

    return prompt_text.replace("{kategorien_block}", topic_block)


def erstellte_geschichte(topics):
    """
    Erstellt eine humorvolle Geschichte aus fünf Themen.
    """

    # Lädt zufällig eines der vorhandenen Prompt-Templates.
    template_file, prompt_text = lade_zufalls_prompt()

    # Formatiert die Themen für den Prompt.
    topic_block = generiere_topic_block(topics)

    # Fügt die Themen in das Prompt-Template ein.
    prompt = erstelle_finalen_prompt(prompt_text, topic_block)

    # Sendet den Prompt an das OpenAI-Modell.
    response = client.responses.create(
        model="gpt-5-nano",
        reasoning={"effort": "medium"},
        input=prompt
    )

    return topic_block, template_file, response.output_text.strip()


def hole_geschichten(artikel):
    """
    Erstellt eine echte und eine erfundene Geschichte
    aus einem Wikipedia-Artikel.
    """

    # Prompt zur Erzeugung zweier Geschichten im JSON-Format.
    prompt = f"""
        Du bist ein sarkastischer Comedy-Autor und schreibst zwei kurze
        Geschichten auf Deutsch, die im Stil nicht zu unterscheiden sind.

        Artikel-Titel:
        {artikel.get('titel', 'Unbekannt')}

        Artikel-Inhalt:
        {artikel.get('artikeltext', '')}

        Schreibe zwei Geschichten:

        "echt"  - erzählt, worum es in dem Artikel geht. Wer sie liest,
                  soll danach wissen, was die Sache ist.
        "luege" - ist frei erfunden, klingt aber wie ein echter
                  Wikipedia-Sachverhalt. Nichts Magisches, nichts
                  Übernatürliches.

        In BEIDEN Geschichten verboten:
        - Jahreszahlen und exakte Zahlen
        - mehr als zwei Eigennamen

        Gleich sein müssen: Länge, Ton, Humor und Aufbau.
        Verschieden sein müssen: Personen, Orte, Handlung und jeder
        einzelne Satz. Die beiden Geschichten dürfen keine einzige
        Formulierung gemeinsam haben.

        Aufbau, für beide Geschichten identisch:
        1. Ein Satz, der die Szene eröffnet und zwei Personen mit
           Namen einführt.
        2. Zwei bis drei Sätze Handlung.
        3. Beide Personen kommen mit wörtlicher Rede zu Wort.
        4. Ein kurzer letzter Satz, der überrascht.

        Regeln:
        - Jede Geschichte 80 bis 110 Wörter. Kürzer ist nicht erlaubt.
        - Vollständige, gut lesbare Sätze. Keine Stichworte und keine
          aneinandergereihten Begriffe.
        - Trockener, sarkastischer Humor, Übertreibungen erlaubt.
        - Erfinde Namen für die handelnden Personen.
        - Keine Formulierungen wie "laut Wikipedia", "tatsächlich",
          "angeblich" oder "erfunden".
        - Kein Hinweis darauf, welche Geschichte wahr ist.
        - Die erfundene Geschichte darf keine Fakten aus dem
          Artikel übernehmen.
        - Der letzte Satz muss überraschen und witzig sein.
          Kündige ihn nicht an.
        - Diese Wörter dürfen im Text nicht vorkommen:
          Pointe, Fazit, Moral.
        - Übernimm keine Formulierungen aus diesen Anweisungen wörtlich.

        Antworte ausschließlich als gültiges JSON:

        {{
            "echt": "...",
            "luege": "..."
        }}
        """

    # Erzwingt eine JSON-Antwort des Modells.
    response = client.responses.create(
        model = "gpt-5-nano",
        reasoning = {"effort": "medium"},
        input = prompt,
        text = {
            "format": {
            "type": "json_object"
            }
        }
    )

    antwort_text = response.output_text.strip()

    try:
        # Wandelt die JSON-Antwort in ein Python-Dictionary um.
        geschichten = json.loads(antwort_text)

    except json.JSONDecodeError:
        raise ValueError(
            f"Ungültige JSON-Antwort erhalten:\n{antwort_text}"
        )

    # Prüft, ob beide erwarteten Geschichten vorhanden sind.
    if "echt" not in geschichten or "luege" not in geschichten:
        raise ValueError(
            "JSON enthält nicht die erwarteten Schlüssel."
        )

    return geschichten


def main():
    """
    Hauptprogramm.
    """

    # Holt fünf zufällige Wikipedia-Themen.
    topics = get_random_titles(5)

    # Erstellt eine Geschichte aus den Themen.
    geschichte = erstellte_geschichte(topics)

    artikel = {
        "titel": "Test",
        "text": "Ein kurzer Beispielartikel."
    }

    # Erstellt eine echte und eine erfundene Geschichte.
    geschichten = hole_geschichten(artikel)

    print("\n\nGesamtes Dictionary:")
    print(geschichten)

    bezeichnungen = {
        "echt": "Echte Geschichte",
        "luege": "Lügengeschichte"
    }


if __name__ == "__main__":
    main()
