import textwrap

from dotenv import load_dotenv

from openai import OpenAI


load_dotenv()


def erstellte_geschichte(topics):
    client = OpenAI()

    prompt = f"""
Du bist ein preisgekrönter Comedy-Autor.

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
- Maximal 300 Wörter
"""

    response = client.responses.create(
        model="gpt-5-nano",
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

    for line in textwrap.wrap(geschichte, width=100):
        print(line)
