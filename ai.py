import json

import textwrap

from dotenv import load_dotenv

from openai import OpenAI


load_dotenv()


def erstellte_geschichte(topics):
    client = OpenAI()

    prompt = f"""
Du bist ein sakstischer preisgekrönter Comedy-Autor.

Schreibe eine originelle und witzige Geschichte auf Deutsch.

Die Geschichte muss diese fünf Wikipedia-Themen kreativ miteinander verbinden:

- {topics[0]}
- {topics[1]}
- {topics[2]}
- {topics[3]}
- {topics[4]}

Vorgaben:
- Humorvoll und überraschend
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

    return response.output_text


if __name__ == '__main__':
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

    for line in textwrap.wrap(geschichte, width=80):
        print(line)


def hole_geschichten(artikel):
    client = OpenAI()

    prompt = f"""
Basierend auf dem folgenden Wikipedia-Artikel, erstelle zwei kurze Geschichten.

Artikel-Titel: {artikel.get('titel', 'Unbekannt')}
Artikel-Inhalt: {artikel.get('text', '')}

Die erste Geschichte ("wahr") soll die tatsächlichen Fakten des Artikels enthalten, diese aber in eine skurrile, sarkastische und humorvolle Geschichte mit absurden Dialogen und einer überraschenden Pointe verpacken.

Die zweite Geschichte ("falsch") soll komplett erfunden sein, aber so glaubwürdig klingen, dass sie auf den ersten Blick ebenfalls wahr sein könnte. Sie soll denselben Humorstil besitzen und ähnlich überzeugend wirken.

Regeln:
- Beide Geschichten dürfen maximal 50 Wörter lang sein.
- Beide Geschichten sollen ungefähr gleich glaubwürdig wirken.
- Kein Hinweis darauf, welche Geschichte wahr oder falsch ist.
- Keine Formulierungen wie "laut Wikipedia", "tatsächlich" oder "erfunden".
- Skurriler, sarkastischer und trockener Humor ist ausdrücklich erwünscht.
- Übertreibungen, absurde Situationen und unerwartete Wendungen sind willkommen.
- Jede Geschichte endet mit einer witzigen Pointe.
- Schreibe flüssig und natürlich.

Antworte ausschließlich als gültiges JSON-Objekt.
Kein Markdown, kein Codeblock und keine zusätzliche Erklärung.

{{
    "wahr": "...",
    "falsch": "..."
}}
"""

    response = client.responses.create(
        model="gpt-5-nano",
        reasoning={"effort": "minimal"},
        input=prompt
    )

    antwort_text = response.output_text.strip()

    return json.loads(antwort_text)


if __name__ == "__main__":
    artikel = {
        "titel": "Test",
        "text": "Ein kurzer Beispielartikel."
    }

    geschichten = hole_geschichten(artikel)

    print("Gesamtes Dictionary:")
    print(geschichten)

    for typ in ("wahr", "falsch"):
        print(f"\n{typ.capitalize()}e Geschichte:\n")

        for line in textwrap.wrap(geschichten[typ], width=80):
            print(line)