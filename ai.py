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
        reasoning={"effort": "medium"},
        input=prompt
    )

    return response.output_text.strip()


def hole_geschichten(artikel):
    """
    Erstellt eine echte und eine erfundene Geschichte
    aus einem Wikipedia-Artikel.
    """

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

    response = client.responses.create(
        model="gpt-5-nano",
        reasoning={"effort": "medium"},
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

    topics = get_random_titles()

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


if __name__ == "__main__":
    main()