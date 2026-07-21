import json
import textwrap

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI()


def erstellte_geschichte(topics):
    """
    Erstellt eine humorvolle Geschichte aus fünf Themen.
    """

    if len(topics) != 5:
        raise ValueError(
            "Es müssen genau fünf Themen übergeben werden."
        )

    prompt = f"""
Du bist ein sarkastischer, preisgekrönter Comedy-Autor.

Schreibe eine originelle und witzige Geschichte auf Deutsch.

Die Geschichte muss diese fünf Wikipedia-Themen kreativ miteinander verbinden:

- {topics[0]}
- {topics[1]}
- {topics[2]}
- {topics[3]}
- {topics[4]}

Vorgaben:
- Humorvoll und überraschend
- Sarkastischer und trockener Humor
- Natürliche Dialoge
- Alle Themen sind wichtig für die Handlung
- Ein klarer Anfang, Mittelteil und Schluss
- Abschluss mit einer witzigen Pointe
- Maximal 100 Wörter
"""

    response = client.responses.create(
        model="gpt-5-nano",
        reasoning={"effort": "minimal"},
        input=prompt
    )

    return response.output_text.strip()


def hole_geschichten(artikel):
    """
    Erstellt eine echte und eine erfundene Geschichte
    aus einem Wikipedia-Artikel.
    """

    prompt = f"""
Basierend auf dem folgenden Wikipedia-Artikel,
erstelle zwei kurze Geschichten.

Artikel-Titel:
{artikel.get('titel', 'Unbekannt')}

Artikel-Inhalt:
{artikel.get('text', '')}

Die erste Geschichte ("echt") soll die tatsächlichen Fakten
des Artikels enthalten, diese aber in eine skurrile,
sarkastische und humorvolle Geschichte mit absurden Dialogen
und einer überraschenden Pointe verpacken.

Die zweite Geschichte ("luege") soll komplett erfunden sein,
aber so glaubwürdig klingen, dass sie auf den ersten Blick
ebenfalls wahr sein könnte.

Regeln:
- Beide Geschichten maximal 50 Wörter
- Beide Geschichten ungefähr gleich glaubwürdig
- Kein Hinweis darauf, welche Geschichte wahr oder falsch ist
- Keine Formulierungen wie "laut Wikipedia",
  "tatsächlich" oder "erfunden"
- Skurriler, sarkastischer und trockener Humor
- Übertreibungen und absurde Situationen erlaubt
- Jede Geschichte endet mit einer Pointe

Antworte ausschließlich als gültiges JSON:

{{
    "echt": "...",
    "luege": "..."
}}
"""

    response = client.responses.create(
        model="gpt-5-nano",
        reasoning={"effort": "minimal"},
        input=prompt,
        text={
            "format": {
                "type": "json_object"
            }
        }
    )

    antwort_text = response.output_text.strip()

    try:
        geschichten = json.loads(antwort_text)

    except json.JSONDecodeError:
        raise ValueError(
            f"Ungültige JSON-Antwort erhalten:\n{antwort_text}"
        )

    if "echt" not in geschichten or "luege" not in geschichten:
        raise ValueError(
            "JSON enthält nicht die erwarteten Schlüssel."
        )

    return geschichten


def main():
    """
    Hauptprogramm.
    """

    topics = [
        "Kölner Dom",
        "Quantenmechanik",
        "Gummibärchen",
        "Sokrates",
        "Steuererklärung"
    ]

    geschichte = erstellte_geschichte(topics)

    print("\nThemen:")
    for topic in topics:
        print(f"- {topic}")

    print("\nGeschichte:\n")

    for line in textwrap.wrap(
        geschichte,
        width=80
    ):
        print(line)


    artikel = {
        "titel": "Test",
        "text": "Ein kurzer Beispielartikel."
    }

    geschichten = hole_geschichten(artikel)

    print("\n\nGesamtes Dictionary:")
    print(geschichten)

    bezeichnungen = {
        "echt": "Echte Geschichte",
        "luege": "Lügengeschichte"
    }

    for typ in ("echt", "luege"):
        print(f"\n{bezeichnungen[typ]}:\n")

        for line in textwrap.wrap(
            geschichten[typ],
            width=80
        ):
            print(line)


if __name__ == "__main__":
    main()